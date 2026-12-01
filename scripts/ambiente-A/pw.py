import sys,time
from playwright.sync_api import sync_playwright
mode=sys.argv[1];res={}
def step(k,f):
    try:res[k]=f()
    except Exception as e:res[k]='FALHA: '+str(e).split('\n')[0][:110]
with sync_playwright() as p:
    b=p.chromium.connect_over_cdp('http://127.0.0.1:9333') if mode=='obscura' else p.chromium.launch(headless=True,args=['--no-sandbox'],executable_path='/usr/bin/google-chrome')
    ctx=b.contexts[0] if b.contexts else b.new_context()
    pg=ctx.new_page();pg.set_default_timeout(8000)
    step('goto',lambda:pg.goto('http://127.0.0.1:8765/form.html').status)
    step('fill+click',lambda:(pg.fill('#n','Edu'),pg.click('#b'),pg.text_content('#r'))[2])
    step('iframe click',lambda:(pg.frame_locator('#fr').locator('#ib').click(),pg.text_content('#r2'))[1])
    step('evaluate',lambda:pg.evaluate('1+1'))
    step('wait_for_selector js',lambda:(pg.goto('http://127.0.0.1:8765/js.html'),pg.wait_for_function("document.getElementById('t').textContent=='timeout-ok'"),pg.text_content('#t'))[2])
    step('shadow locator',lambda:pg.locator('x-el b').text_content())
    step('screenshot bytes',lambda:len(pg.screenshot()))
    step('pdf bytes',lambda:len(pg.pdf()))
    step('cookies',lambda:(ctx.add_cookies([{'name':'a','value':'1','url':'http://127.0.0.1:8765'}]),len(ctx.cookies()))[1])
    step('route intercept',lambda:(pg.route('**/data.json',lambda r:r.fulfill(body='{"valor":"interceptado"}',content_type='application/json')),pg.goto('http://127.0.0.1:8765/js.html'),pg.wait_for_timeout(800),pg.text_content('#a'))[3])
for k,v in res.items():print(f'{k:22} {v}')
