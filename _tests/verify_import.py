"""Suno Forge 0.8.0 (A14 M1) verification: lyric file import (.txt / .docx) + Replace / New song / Add prompt.
Run: python3 mkfix_lyrics.py   (once)   then   python3 verify_import.py
Env: FORGE=path to suno-forge.html · CHROME=chrome binary · SHOTS=folder for screenshots (optional)"""
import sys, os, asyncio, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from playwright.async_api import async_playwright
import olmock
HERE = os.path.dirname(os.path.abspath(__file__))
FORGE = os.environ.get('FORGE', os.path.join(HERE, '..', 'suno-forge.html')); CHROME = os.environ.get('CHROME', '/usr/bin/google-chrome')
FX = os.path.join(HERE, 'lyrics'); F = 'file://' + os.path.abspath(FORGE); SHOTS = os.environ.get('SHOTS')
T = json.load(open(os.path.join(FX, 'truth.json'), encoding='utf-8'))
R = []; ERRS = []
def ok(name, cond, info=''):
    R.append((name, bool(cond))); print(('PASS ' if cond else 'FAIL ') + name + (f'  [{info}]' if info and not cond else ''))
async def ev(pg, js, arg=None): return await (pg.evaluate(js, arg) if arg is not None else pg.evaluate(js))
async def page(b, lv='int', w=1600, h=1000, label='', ctx=None):
    ctx = ctx or await b.new_context(viewport={'width': w, 'height': h})
    await ctx.add_init_script(f"if(!sessionStorage.getItem('init')){{sessionStorage.setItem('init',1);localStorage.setItem('sf.launched','true');localStorage.setItem('sf.level','\"{lv}\"')}}")
    pg = await ctx.new_page(); pg.on('pageerror', lambda e: ERRS.append(f'{label}: {e}'))
    await pg.route('http://localhost:11434/**', olmock.install(pg, 'ready', 0))
    await pg.goto(F); await pg.wait_for_timeout(900); return pg
DLG = "$('#lyrDlg').open"
async def pick(pg, *names):
    await pg.set_input_files('#lyrFile', [os.path.join(FX, n) for n in names])
    await pg.wait_for_function(DLG, timeout=10000)
async def choose(pg, v):
    await pg.click(f"#lyrDlg button[value='{v}']"); await pg.wait_for_timeout(150)
async def clear(pg): await ev(pg, "(()=>{S.sheet=clone(emptyState().sheet);store.set('work',S);renderSheet()})()")
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
        pg = await page(b, 'int', label='int')
        # entry points
        ok('palette: Lyrics import sits at the top, above Audio', await ev(pg, "!!$('#palLyr [data-lyr]')&&$('#palLyr').compareDocumentPosition($('#palAudio'))===4"))
        ok('strip: "Import a lyrics file" button', await ev(pg, "!!$('#lyrStrip')"))
        ok('Ctrl+K lists "Import lyrics file"', await ev(pg, "kpItems().some(i=>i.l.startsWith('Import lyrics file'))"))
        ok('Intermediate empty state has an import button', await ev(pg, "!!$('#canvasInner [data-lyrimport]')"))
        ok('no Lyric sheet until something is imported', await ev(pg, "$('#lsheetWrap').innerHTML===''"))
        # every good fixture: exact text, tags kept, nothing split
        for name, want in T['good'].items():
            await clear(pg); await pick(pg, name)
            facts = await ev(pg, "$('#lyrDlg .lfacts').innerText")
            await choose(pg, 'replace')
            got = await ev(pg, "S.sheet.text"); ta = await ev(pg, "$('#lsheetTx').value")
            ok(f'{name}: imported exactly', got == want and ta == want, repr(got[:120]))
            ok(f'{name}: one import, every line tagged #1', await ev(pg, "S.sheet.imports.length===1&&S.sheet.src.length===S.sheet.text.split('\\n').length&&S.sheet.src.every(x=>x===0)"))
        ok('dialog shows quick facts before you choose (lines · stanzas · words · tags)', 'lines' in facts and 'stanza' in facts and 'words' in facts and 'tag' in facts, facts)
        # Replace keeps the song; tags kept; nothing split into the canvas
        await ev(pg, "$('#eSample')?.click()"); await pg.wait_for_timeout(200)
        before = await ev(pg, "JSON.stringify({raw:S.lyricsRaw,n:secs().length})")
        await clear(pg); await pick(pg, 'utf8.txt')
        ok('Replace text mentions the song stays', 'song stays' in (await ev(pg, "$('#lyrDlg button[value=replace]').innerText")))
        await choose(pg, 'replace')
        ok('Replace: song canvas untouched', await ev(pg, "JSON.stringify({raw:S.lyricsRaw,n:secs().length})") == before)
        ok('tags kept as written ([Chorus: gang vocals])', await ev(pg, "S.sheet.text.includes('[Chorus: gang vocals]')"))
        # Add to current: import #2 below, with its own tag
        await pick(pg, 'second.txt')
        ok('Add option names the next import number', 'import #2' in (await ev(pg, "$('#lyrDlg button[value=add]').innerText")))
        await choose(pg, 'add')
        want = T['good']['utf8.txt'] + '\n\n' + T['good']['second.txt']
        ok('Add: appended below with a blank line between', await ev(pg, "S.sheet.text") == want)
        n1 = len(T['good']['utf8.txt'].split('\n'))
        ok('Add: lines remember which import they came from', await ev(pg, f"S.sheet.imports.length===2&&S.sheet.src.slice(0,{n1}).every(x=>x===0)&&S.sheet.src.slice({n1}).every(x=>x===1)&&S.sheet.src.length===S.sheet.text.split('\\n').length"))
        ok('Add: caret lands at the start of the new import', await ev(pg, f"document.activeElement===$('#lsheetTx')&&$('#lsheetTx').selectionStart===S.sheet.text.split('\\n').slice(0,{n1+1}).join('\\n').length+1"))
        ok('header lists both imports', await ev(pg, "$$('#lsheet .limp').length===2&&$('#lsheet').innerText.includes('second.txt')"))
        # keyboard: A adds, R replaces
        await pick(pg, 'third.txt'); await pg.keyboard.press('a'); await pg.wait_for_timeout(150)
        ok('key A = Add to current (import #3)', await ev(pg, "!$('#lyrDlg').open&&S.sheet.imports.length===3&&S.sheet.text.endsWith('Third import, no tags')&&S.sheet.src.at(-1)===2"))
        ok('pressing A in the dialog did not leak to Forge shortcuts', await ev(pg, "!MOP&&!$('.pop')"))
        # editing keeps line tags (prefix/suffix line diff)
        await ev(pg, """(()=>{const ta=$('#lsheetTx');const L=ta.value.split('\\n');L.splice(1,0,'typed new line');L[L.length-1]+=' (edited)';ta.value=L.join('\\n');ta.dispatchEvent(new Event('input',{bubbles:true}))})()""")
        ok('typing: inserted line takes its block’s tag, edited line keeps its own', await ev(pg, "S.sheet.src[1]===0&&S.sheet.src.at(-1)===2&&S.sheet.src.length===S.sheet.text.split('\\n').length&&S.sheet.text.includes('typed new line')"))
        await pg.wait_for_timeout(600)
        ok('typing is saved (survives reload)', await ev(pg, "JSON.parse(localStorage.getItem('sf.work')).sheet.text.includes('(edited)')"))
        # Cancel / Esc change nothing
        snap = await ev(pg, "JSON.stringify(S.sheet)")
        await pick(pg, 'cp1252.txt'); await choose(pg, 'cancel')
        await pick(pg, 'cp1252.txt')
        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(150)
        now = await ev(pg, "JSON.stringify(S.sheet)"); dl = await ev(pg, DLG)
        ok('Cancel and Esc change nothing', now == snap and not dl, f'open={dl} same={now==snap} {snap[:150]} || {now[:150]}')
        # undo an import (Ctrl+Z outside the box)
        await pick(pg, 'second.txt'); await choose(pg, 'replace')
        await ev(pg, "document.activeElement.blur()"); await pg.keyboard.press('Control+z'); await pg.wait_for_timeout(200)
        ok('Ctrl+Z undoes an import', await ev(pg, "JSON.stringify(S.sheet)") == snap)
        # several files at once → asked one by one
        await clear(pg); await pg.set_input_files('#lyrFile', [os.path.join(FX, 'second.txt'), os.path.join(FX, 'third.txt')])
        await pg.wait_for_function(DLG)
        ok('2 files: first dialog says 1 more after this', '1 more file' in (await ev(pg, "$('#lyrDlg').innerText")))
        await choose(pg, 'replace'); await pg.wait_for_function(DLG)
        ok('2 files: second dialog follows', 'third.txt' in (await ev(pg, "$('#lyrDlg').innerText")))
        await choose(pg, 'add')
        ok('2 files: both imported in order', await ev(pg, "S.sheet.imports.map(i=>i.name).join()==='second.txt,third.txt'"))
        # New song
        await ev(pg, "(()=>{S=sampleState();normS();store.set('work',S);setView('ready')})()")
        await pick(pg, 'utf8.txt'); await choose(pg, 'new')
        ok('New song: fresh song, file in its Lyric sheet', await ev(pg, "songEmpty()&&S.title===''&&S.sheet.text.startsWith('[Verse 1]')&&$('#lsheetTx').value===S.sheet.text"))
        await ev(pg, "document.activeElement.blur()"); await pg.keyboard.press('Control+z'); await pg.wait_for_timeout(250)
        ok('New song: Ctrl+Z brings the old song back', await ev(pg, "S.title==='Rust on the Radio'&&secs().length>3"))
        # saved with the song, restored on open
        await clear(pg); await pick(pg, 'pydocx.docx'); await choose(pg, 'replace')
        await ev(pg, "store.set('formats',{html:false,md:false,json:false})"); await ev(pg, "saveSong()"); await pg.wait_for_timeout(300)
        ok('saved song carries the Lyric sheet', await ev(pg, "songs().find(e=>e.id===S.song.id).state.sheet.text===S.sheet.text"))
        await clear(pg); await ev(pg, "openSong(songs().find(e=>e.id===S.song.id))"); await pg.wait_for_timeout(200)
        ok('opening the song restores the Lyric sheet', await ev(pg, f"S.sheet.text==={json.dumps(T['good']['pydocx.docx'])}&&$('#lsheetTx').value===S.sheet.text"))
        # bad files → clear message, nothing changes
        snap = await ev(pg, "JSON.stringify(S.sheet)")
        for name, code in T['bad'].items():
            await pick(pg, name)
            txt = await ev(pg, "$('#lyrDlg .lerr')?.innerText||''")
            ok(f'{name}: message "{code}"', await ev(pg, f"LYR_ERR['{code}'][0]") in txt, txt[:80])
            await pg.click("#lyrDlg button[value='ok']"); await pg.wait_for_timeout(100)
        ok('bad files changed nothing', await ev(pg, "JSON.stringify(S.sheet)") == snap)
        # drop anywhere routes by type
        await clear(pg)
        data = open(os.path.join(FX, 'second.txt'), 'rb').read()
        await ev(pg, """b=>{const dt=new DataTransfer();dt.items.add(new File([new Uint8Array(b)],'dropped.txt',{type:'text/plain'}));
            document.body.dispatchEvent(new DragEvent('dragenter',{dataTransfer:dt,bubbles:true}));window.__ovt=$('#audOvT').textContent;window.__ov=!$('#audOv').hidden;
            document.body.dispatchEvent(new DragEvent('drop',{dataTransfer:dt,bubbles:true,cancelable:true}))}""", list(data))
        await pg.wait_for_function(DLG)
        ok('dragging a .txt shows "Drop to import lyrics"', await ev(pg, "window.__ov&&window.__ovt==='Drop to import lyrics'"))
        ok('dropping a .txt opens the lyrics dialog (not audio)', await ev(pg, "$('#lyrDlg').innerText.includes('dropped.txt')&&AUD.st!=='err'"))
        await choose(pg, 'replace')
        ok('dropped .txt imported', await ev(pg, "S.sheet.text") == T['good']['second.txt'])
        await ev(pg, """(()=>{const dt=new DataTransfer();dt.items.add(new File([new Uint8Array(10)],'old.doc',{type:'application/msword'}));
            document.body.dispatchEvent(new DragEvent('drop',{dataTransfer:dt,bubbles:true,cancelable:true}))})()""")
        await pg.wait_for_function(DLG)
        ok('dropping a .doc explains Save As .docx/.txt', 'Old Word file' in (await ev(pg, "$('#lyrDlg').innerText")))
        await pg.click("#lyrDlg button[value='ok']")
        await ev(pg, """(()=>{const dt=new DataTransfer();dt.items.add(new File([new Uint8Array(10)],'x.mp3',{type:'audio/mpeg'}));
            document.body.dispatchEvent(new DragEvent('dragenter',{dataTransfer:dt,bubbles:true}));window.__ovt=$('#audOvT').textContent;
            document.body.dispatchEvent(new DragEvent('drop',{dataTransfer:dt,bubbles:true,cancelable:true}))})()""")
        await pg.wait_for_function("AUD.st!=='work'", timeout=20000)
        ok('audio still goes to the audio analyzer', await ev(pg, "!$('#lyrDlg').open&&AUD.file&&AUD.file.name==='x.mp3'&&window.__ovt==='Drop to analyze this song'"))
        # fold / copy / clear
        await clear(pg); await pick(pg, 'utf8.txt'); await choose(pg, 'replace')
        await pg.click("#lsheet [data-ls='fold']")
        ok('fold hides the text box', await ev(pg, "$('#lsheet').classList.contains('folded')&&!$('#lsheetTx').offsetParent"))
        await pg.click("#lsheet [data-ls='fold']")
        await pg.click("#lsheet [data-ls='clear']")
        ok('clear empties the sheet (Ctrl+Z brings it back)', await ev(pg, "!S.sheet.text&&$('#lsheetWrap').innerHTML===''"))
        await pg.keyboard.press('Control+z'); await pg.wait_for_timeout(150)
        ok('…and Ctrl+Z brings it back', await ev(pg, "S.sheet.text.startsWith('[Verse 1]')"))
        # layout: widths, levels, no horizontal overflow, dialog fits
        await ev(pg, "(()=>{S=sampleState();normS();store.set('work',S);setView('ready')})()")
        await pick(pg, 'utf8.txt'); await choose(pg, 'replace'); await pick(pg, 'second.txt'); await choose(pg, 'add')
        for lv in ['beg', 'int', 'adv']:
            await ev(pg, f"setLevel('{lv}',true)"); await pg.wait_for_timeout(150)
            for wd in [1920, 1366, 1100, 760, 420]:
                await pg.set_viewport_size({'width': wd, 'height': 900}); await pg.wait_for_timeout(120)
                r = await ev(pg, """(()=>{const W=innerWidth,s=$('#lsheet').getBoundingClientRect(),c=$('#canvas').getBoundingClientRect();
                    return [document.scrollingElement.scrollWidth<=W+1, s.right<=c.right+1&&s.left>=c.left-1, $('#lsheetTx').scrollWidth<=$('#lsheetTx').clientWidth+1]})()""")
                ok(f'{lv} @ {wd}px: sheet fits, no sideways scroll', all(r), r)
                if SHOTS and lv == 'int' and wd in (1366, 420): await pg.screenshot(path=os.path.join(SHOTS, f'sheet-{wd}.png'))
        await ev(pg, "setLevel('int',true)")
        for wd in [1366, 420]:
            await pg.set_viewport_size({'width': wd, 'height': 800}); await pick(pg, 'pydocx.docx')
            r = await ev(pg, "(()=>{const d=$('#lyrDlg').getBoundingClientRect();return d.left>=0&&d.right<=innerWidth&&d.top>=0&&d.bottom<=innerHeight})()")
            ok(f'dialog fits at {wd}px', r)
            if SHOTS: await pg.screenshot(path=os.path.join(SHOTS, f'dialog-{wd}.png'))
            await choose(pg, 'cancel')
        # beginner + advanced empty states have the import button
        for lv in ['beg', 'adv']:
            p2 = await page(b, lv, label=lv)
            ok(f'{lv} empty state has an import button', await ev(p2, "!!$('#canvasInner [data-lyrimport]')"))
            await p2.close()
        # focus mode hides the sheet
        await pg.set_viewport_size({'width': 1600, 'height': 1000}); await ev(pg, "focusCard('lyr')"); await pg.wait_for_timeout(150)
        ok('focus mode hides the Lyric sheet', await ev(pg, "!$('#lsheet').offsetParent")); await ev(pg, "unfocus()")
        await b.close()
    n = sum(1 for _, c in R if c); print('\n' + '=' * 60); print(f'{n}/{len(R)} checks passed · page errors: {len(ERRS)}')
    for e in ERRS[:10]: print('  ERR', e)
    sys.exit(0 if n == len(R) and not ERRS else 1)
asyncio.run(main())
