"""Suno Forge 0.7.0 (A12 M1) verification: audio import + in-page analysis.
Run: python3 mkfixtures.py audio   (once)   then   python3 verify_audio.py
Env: FORGE=path to suno-forge.html · CHROME=chrome binary · AUDIO=fixture folder (default ./audio)"""
import sys, os, asyncio, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from playwright.async_api import async_playwright
import olmock
HERE = os.path.dirname(os.path.abspath(__file__))
FORGE = os.environ.get('FORGE', os.path.join(HERE, '..', 'suno-forge.html')); CHROME = os.environ.get('CHROME', '/usr/bin/google-chrome')
AUD = os.environ.get('AUDIO', os.path.join(HERE, 'audio')); F = 'file://' + os.path.abspath(FORGE)
TRUTH = json.load(open(os.path.join(AUD, 'truth.json')))
R = []; ERRS = []
def ok(name, cond, info=''):
    R.append((name, bool(cond))); print(('PASS ' if cond else 'FAIL ') + name + (f'  [{info}]' if info and not cond else ''))
async def ev(pg, js): return await pg.evaluate(js)
async def page(b, lv='int', w=1600, h=1000, label='', keep=None):
    ctx = keep or await b.new_context(viewport={'width': w, 'height': h})
    if not keep: await ctx.add_init_script(f"if(!sessionStorage.getItem('init')){{sessionStorage.setItem('init',1);localStorage.setItem('sf.launched','true');localStorage.setItem('sf.level','\"{lv}\"')}}")
    pg = await ctx.new_page(); pg.on('pageerror', lambda e: ERRS.append(f'{label}: {e}'))
    await pg.route('http://localhost:11434/**', olmock.install(pg, 'ready', 0))
    await pg.goto(F); await pg.wait_for_timeout(900); return pg
async def analyze(pg, name, timeout=90000):
    await pg.set_input_files('#audFile', os.path.join(AUD, name))
    await pg.wait_for_function("AUD.st!=='work'", timeout=timeout)
    return await ev(pg, "AUD.st==='err'?{err:AUD.err}:{key:S.audio.res.key.name,bpm:S.audio.res.tempo.bpm,meter:S.audio.res.meter.time,loops:S.audio.res.chords.progression.map(p=>p.bars),ms:S.audio.ms,dur:S.audio.res.duration}")
OVER = """(()=>{const P=$('#palAudio');const W=innerWidth;const bad=[...P.querySelectorAll('*')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.right>P.getBoundingClientRect().right+1}).slice(0,3).map(e=>e.className||e.tagName);return [document.scrollingElement.scrollWidth<=W+1,P.scrollWidth<=P.clientWidth+1,bad]})()"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME, args=['--no-sandbox'])
        pg = await page(b, 'int', label='int')
        await pg.click('#eSample'); await pg.wait_for_timeout(200)
        ok('idle: Audio drop zone sits at the top of the palette', await ev(pg, "$('#palAudio .aud-drop')!==null&&$('#palAudio').compareDocumentPosition($('#palDyn'))===4"))
        ok('idle: strip has an "Analyze a song file" button', await ev(pg, "!!$('#audStrip')"))
        ok('Ctrl+K lists "Analyze a song file"', await ev(pg, "kpItems().some(i=>i.l.startsWith('Analyze a song file'))"))
        # accuracy on fixtures with known answers
        for name, t in TRUTH.items():
            r = await analyze(pg, name)
            if 'err' in r: ok(f'{name}: analyzed', False, r); continue
            got = r['loops']; rot = lambda L: {' | '.join(L[i:] + L[:i]) for i in range(len(L))}
            ok(f"{name}: key {t['key']}", r['key'] == t['key'], r['key'])
            ok(f"{name}: tempo {t['bpm']} BPM (±2%)", abs(r['bpm'] - t['bpm']) / t['bpm'] < .02, round(r['bpm'], 1))
            ok(f"{name}: time {t['meter']}/4", r['meter'] == f"{t['meter']}/4", r['meter'])
            for want in t['loops']: ok(f"{name}: chord loop {' – '.join(want)}", any(' | '.join(want) in rot(g) for g in got), got)
            if r['dur'] > 170: ok(f"{name}: 3-minute file analyzed in under 20 s ({r['ms']/1000:.1f} s)", r['ms'] < 20000, r['ms'])
        # a result is on screen: no overflow at three palette widths, all levels
        for lv in ['beg', 'int', 'adv']:
            await ev(pg, f"setLevel('{lv}',true)"); await ev(pg, "showAudio()"); await pg.wait_for_timeout(250)
            bad = []
            for w in [1920, 1366, 1024, 700]:
                await pg.set_viewport_size({'width': w, 'height': 900}); await pg.wait_for_timeout(250)
                if await ev(pg, "isOverlay('left')"): await ev(pg, "openSheet('left')"); await pg.wait_for_timeout(200)
                o = await ev(pg, OVER)
                if not (o[0] and o[1] and not o[2]): bad.append(f'{w}:{o}')
                await ev(pg, "closeSheets()")
            ok(f'result panel fits the palette at 4 widths ({lv})', not bad, bad)
        await pg.set_viewport_size({'width': 1600, 'height': 1000}); await ev(pg, "setLevel('int',true)"); await pg.wait_for_timeout(200)
        # apply flow
        await analyze(pg, 'a-minor-120.wav')
        f0 = await ev(pg, "JSON.stringify(S.facts)")
        await pg.click('#palAudio [data-aud=key][data-v="C major"]')
        ok('picking the relative key changes what Apply writes', await ev(pg, "audVals().key") == 'C major')
        await pg.click('#palAudio [data-aud=key][data-v="A minor"]')
        await pg.click('#palAudio [data-aud=bpm][data-v="60"]')
        ok('half-time button changes the tempo to apply', await ev(pg, "audVals().tempo") == '60')
        await pg.click('#palAudio [data-aud=bpm][data-v="120"]')
        await pg.click('#palAudio [data-aud=apply][data-k=key]')
        ok('Apply on Key → Song facts + Style', await ev(pg, "S.facts.key") == 'A minor' and 'A minor' in await ev(pg, "compose().style"))
        ok('…row shows "in facts"', await ev(pg, "!!$('#palAudio .aon')"))
        tag = await ev(pg, "$('#palAudio [data-aud=tag]').dataset.v")
        await pg.click('#palAudio [data-aud=tag]'); await pg.click('#palAudio [data-aud=apply][data-k=all]'); await pg.wait_for_timeout(150)
        fa = await ev(pg, "S.facts")
        ok('Apply all fills Key · Tempo · Time · Chords', fa.get('key') == 'A minor' and fa.get('tempo') == '120' and fa.get('time') == '4/4' and fa.get('chords') == 'Am – F – C – G', fa)
        ok('…and the picked Style idea lands in Style', tag.lower() in (await ev(pg, "compose().style")).lower(), tag)
        ok('…Song facts card shows the chords', await ev(pg, "$('[data-fact=chords]').textContent") == 'Am – F – C – G')
        await pg.keyboard.press('Escape'); await ev(pg, "document.activeElement.blur()"); await pg.keyboard.press('Control+z'); await pg.wait_for_timeout(150)
        ok('Ctrl+Z undoes Apply all', await ev(pg, "S.facts.key") == 'A minor' and await ev(pg, "S.facts.chords||''") == '')
        # persistence
        await pg.reload(); await pg.wait_for_timeout(1000)
        ok('analysis survives a reload (kept with the song)', await ev(pg, "!!$('#palAudio .aud-res')&&S.audio.file.name") == 'a-minor-120.wav')
        sheet = await ev(pg, "songSheetHTML({state:S,name:'t',ver:1,saved:'now'})")
        ok('song sheet lists the reference audio', 'Reference audio' in sheet and 'A minor' in sheet)
        ok('song sheet MD lists the reference audio', 'Reference audio' in await ev(pg, "songSheetMD({state:S,name:'t',ver:1,saved:'now'})"))
        # bad files
        for name, code in [('bad-not-audio.mp3', 'decode'), ('bad-silent.wav', 'silent'), ('bad-too-short.wav', 'too-short')]:
            r = await analyze(pg, name)
            ok(f'{name} → "{code}" message', r.get('err') == code and await ev(pg, "!!$('#palAudio .aud-err b')"), r)
        txt = os.path.join(AUD, 'notes.txt'); open(txt, 'w').write('hello')
        r = await analyze(pg, 'notes.txt'); ok('a .txt file → "can’t read this kind of file"', r.get('err') == 'type', r)
        ok('an error keeps the last good analysis', await ev(pg, "S.audio.file.name") == 'a-minor-120.wav')
        # cancel
        await pg.set_input_files('#audFile', os.path.join(AUD, 'bb-major-128-house.wav')); await pg.wait_for_function("AUD.st==='work'&&AUD.step!=='decode'", timeout=20000)
        await pg.click('#palAudio [data-aud=cancel]'); await pg.wait_for_timeout(300)
        ok('Stop cancels and changes nothing', await ev(pg, "AUD.st") == 'idle' and await ev(pg, "S.audio.file.name") == 'a-minor-120.wav')
        await pg.set_input_files('#audFile', os.path.join(AUD, 'c-major-waltz-150.wav')); await pg.wait_for_function("AUD.st==='work'", timeout=20000)
        await pg.keyboard.press('Escape'); await pg.wait_for_timeout(300)
        ok('Esc cancels too', await ev(pg, "AUD.st") == 'idle')
        # drop anywhere
        await ev(pg, """(()=>{const dt=new DataTransfer();dt.items.add(new File([new Uint8Array(2000)],'dropped.mp3',{type:'audio/mpeg'}));
            document.body.dispatchEvent(new DragEvent('dragenter',{dataTransfer:dt,bubbles:true}));window.__ov=!$('#audOv').hidden;
            document.body.dispatchEvent(new DragEvent('drop',{dataTransfer:dt,bubbles:true,cancelable:true}))})()""")
        await pg.wait_for_function("AUD.st!=='work'", timeout=20000)
        ok('dragging a file over Forge shows the drop overlay', await ev(pg, "window.__ov"))
        ok('dropping it anywhere runs the import (bad file → message)', await ev(pg, "AUD.st==='err'&&AUD.file.name==='dropped.mp3'&&$('#audOv').hidden"))
        ok('dragging a Style chip does not trigger the overlay', await ev(pg, """(()=>{DRAG={t:'x'};const dt=new DataTransfer();dt.setData('text/plain','x');document.body.dispatchEvent(new DragEvent('dragenter',{dataTransfer:dt,bubbles:true}));const v=$('#audOv').hidden;DRAG=null;return v})()"""))
        # clear
        await ev(pg, "AUD={st:'idle'};renderAudio()"); await pg.click('#palAudio [data-aud=clear]')
        ok('Clear removes the analysis (Ctrl+Z restores)', await ev(pg, "!S.audio&&!!$('#palAudio .aud-drop')"))
        await pg.context.close()
        # Beginner: palette folded → strip button opens it on the Audio group
        pg = await page(b, 'beg', label='beg'); await pg.click('#eSample') if await pg.locator('#eSample').count() else None
        await pg.wait_for_timeout(200); folded = await ev(pg, "isOverlay('left')")
        await pg.click('#audStrip'); await pg.wait_for_timeout(400)
        ok('Beginner: strip button opens the palette at Audio', folded and await ev(pg, "app.classList.contains('left-open')") and await ev(pg, "(()=>{const r=$('#palAudio').getBoundingClientRect();return r.top>=0&&r.top<innerHeight})()"))
        r = await analyze(pg, 'f-major-78-ballad.wav')
        ok('Beginner: analysis works the same', r.get('key') == 'F major', r)
        await pg.context.close(); await b.close()
    print('\n' + '=' * 60); n = sum(1 for r in R if r[1]); print(f'{n}/{len(R)} audio checks passed · page errors: {len(ERRS)}')
    for e in ERRS[:10]: print('  ERR', e)
asyncio.run(main())
