"""Plays every level through the real buttons. Run: uv run --no-project --with playwright python tests/play_all.py [url] [shots folder]"""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright
URL=sys.argv[1] if len(sys.argv)>1 else (pathlib.Path(__file__).parent.parent/'index.html').as_uri()
SHOTS=sys.argv[2] if len(sys.argv)>2 else None
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome'); bad=[]
        g=await (await b.new_context(viewport={'width':1280,'height':800})).new_page()
        g.on('pageerror',lambda e:bad.append(str(e))); g.on('console',lambda m:bad.append(m.text) if m.type=='error' else None)
        await g.goto(URL+'?fast&l=1')
        lv=await g.evaluate('LV.map(l=>({n:l.name,a:l.ans,r:l.rep,free:l.free,t:l.tiles,pre:l.pre.length,goal:l.goal&&!l.loop,bump:run(l.ans,l.rep,l).some(s=>s.bump)}))')
        for i,l in enumerate(lv):
            if l['free']: continue
            if l['bump'] or not set(l['a'])<=set(l['t']): bad.append(f"{i+1} {l['n']}: leaves the board or lacks a tile")
            # a wrong answer must not win
            await g.click('[data-t]')
            if l['pre'] or len(l['a'])>1 or l['r']>1:
                await g.click('#go'); await g.wait_for_function('!playing')
                if await g.is_visible('#win'): bad.append(f"{i+1}: one tap won")
            await g.click('#clear')
            if l['goal'] and 'L' in l['t']: await g.click('[data-t="L"]')  # a wasted step must still lead to a win or a take-back
            # follow only the light bulb, the way a stuck child would
            for _ in range(60):
                await g.click('#bulb'); h=await g.evaluate("document.querySelector('.hint')?.id||document.querySelector('.hint')?.dataset.t")
                await g.click('.hint',force=True)
                if h=='go': break
            await g.wait_for_function('!playing')
            if not await g.is_visible('#win'): bad.append(f"{i+1} {l['n']}: hints did not win"); await g.evaluate(f'load({i+1})'); continue
            if SHOTS: await g.screenshot(path=f'{SHOTS}/L{i+1:02d}.png')
            await g.click('#next')
        print(len(lv),'levels, done',await g.evaluate('done.size')); print('PROBLEMS',bad) if bad else print('all passed')
        for t in 'r11b22jR':  await g.click(f'[data-t="{t}"]')
        await g.click('#go'); await g.wait_for_function('!playing')
        async with g.expect_download() as d: await g.click('#cam')
        print('saved',(await d.value).suggested_filename)
        for n,w,h,l in (('phone',390,844,21),('ipad',1024,768,21),('ipadp',768,1024,78),('desk',1280,720,78),('short',1366,650,19),('maze',1024,768,36),('fix',1024,768,47),('mirror',1024,768,51),('mem',1024,768,57),('phone2',390,844,42),('tunnel',1024,768,67),('ice',390,844,71),('big',1024,768,77)):
            await g.set_viewport_size({'width':w,'height':h}); await g.goto(URL+f'?l={l}'); await g.click('#bulb') if l!=78 else None
            o=await g.evaluate("({x:document.documentElement.scrollWidth-innerWidth,y:document.documentElement.scrollHeight-innerHeight})"); print(n,'overflow',o)
            if SHOTS: await g.screenshot(path=f'{SHOTS}/v_{n}.png')
        if SHOTS: await g.click('#map'); await g.screenshot(path=f'{SHOTS}/v_map.png')
        sys.exit(bool(bad))
asyncio.run(main())
