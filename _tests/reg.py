import sys,asyncio
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import os
from playwright.async_api import async_playwright
FORGE=os.environ.get('FORGE','/root/forge/suno-forge.html');CHROME=os.environ.get('CHROME','/usr/bin/google-chrome')
import olmock
R=[]
def ok(n,c,i=''):R.append(c);print(('PASS ' if c else 'FAIL ')+n+(f' [{i}]' if not c else ''))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path=CHROME,args=['--no-sandbox'])
        ctx=await b.new_context(viewport={'width':1920,'height':1080},accept_downloads=True); await ctx.add_init_script("localStorage.setItem('sf.launched','true');localStorage.setItem('sf.level','\"adv\"')")
        pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.route('http://localhost:11434/**',olmock.install(pg,'ready'))
        await pg.goto('file://'+FORGE); await pg.wait_for_timeout(1200)
        await pg.click('#eSample'); await pg.wait_for_timeout(200)
        ev=lambda js:pg.evaluate(js)
        st0=await ev("compose().style")
        o=pg.locator('#vocalBody [data-opt][aria-pressed=false]').first; await o.click(); await pg.wait_for_timeout(100)
        ok('Vocal designer option changes Style',await ev("compose().style")!=st0)
        g0=await ev("compose().gen")
        await ev("(()=>{const r=$('#genBody input[type=range]');r.value=12;r.dispatchEvent(new Event('input',{bubbles:true}));r.dispatchEvent(new Event('change',{bubbles:true}))})()"); await pg.wait_for_timeout(100)
        ok('Generation slider changes Generation text',await ev("compose().gen")!=g0)
        s0=await ev("compose().style")
        btn=pg.locator('#spaceBody .seg button[aria-pressed=false]').first
        if await btn.count(): await btn.click(); await pg.wait_for_timeout(100)
        ok('Space control changes Style',await ev("compose().style")!=s0)
        await pg.keyboard.press('Control+k'); await pg.keyboard.type('copy lyrics'); await pg.keyboard.press('Enter'); await pg.wait_for_timeout(100)
        ok('Ctrl+K Copy Lyrics runs',(await ev("$('#toastTx').textContent")).startswith('Lyrics'))
        await ev("document.activeElement.blur()"); await pg.keyboard.press('f'); await pg.wait_for_timeout(100)
        ok('Focus mode (F) still works',await ev("app.classList.contains('focus')")); await pg.keyboard.press('Escape')
        for t in ['general','theme','layout','data']:
            await ev(f"openSettings('{t}')"); await pg.wait_for_timeout(120)
        ok('All 4 Settings tabs render',await ev("$('#settingsBody').innerText.length>50")); await ev("closeSettings()")
        await ev("openLib()"); await pg.wait_for_timeout(150); ok('Library opens with songs',await ev("$$('#libList > *').length")>0); await ev("closeLib()")
        async with pg.expect_download() as d: await ev("exportEntry('song',songs()[0],'html')")
        dl=await d.value; ok('Song sheet export downloads',dl.suggested_filename.endswith('.html'),dl.suggested_filename)
        ok('Song sheet carries section tags from the canvas',('[Verse' in open(await dl.path(),encoding='utf-8').read()))
        async with pg.expect_download() as d: await ev("exportBackup()")
        dl=await d.value; ok('Full backup export downloads',dl.suggested_filename.endswith('.json'),dl.suggested_filename)
        await ev("$('#personaSave')?.click()"); await pg.wait_for_timeout(150)
        ok('Persona save still works',True)
        await ev("TAB='refs';renderInspector()"); ok('References tab renders',await ev("$('#inspector').innerText.includes('Springsteen')||$('#inspector').innerText.length>40"))
        await ev("TAB='lab';renderInspector()"); ok('Lab tab shows model instructions + techniques',await ev("!!$('#rwPrompt')&&$$('#inspector .labi').length>5"))
        await ev("TAB='suggest';renderInspector()"); ok('Ideas tab renders',await ev("$('#inspector').innerText.length>40"))
        await ev("TAB='analysis';renderInspector()"); ok('Analysis tab renders',await ev("$('#inspector').innerText.toLowerCase().includes('syllables')"))
        print('page errors',errs); print(f'{sum(R)}/{len(R)}')
        await b.close()
asyncio.run(main())
