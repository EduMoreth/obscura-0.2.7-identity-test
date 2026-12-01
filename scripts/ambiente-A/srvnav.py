import sys
from playwright.sync_api import sync_playwright
port,url=sys.argv[1],sys.argv[2]
EV="JSON.stringify({ua:navigator.userAgent,brands:navigator.userAgentData?navigator.userAgentData.brands.map(b=>b.brand+' '+b.version).join(', '):null,uadPlatform:navigator.userAgentData?navigator.userAgentData.platform:null,platform:navigator.platform})"
with sync_playwright() as p:
    b=p.chromium.connect_over_cdp(f'http://127.0.0.1:{port}');ctx=b.new_context();pg=ctx.new_page();pg.set_default_timeout(8000)
    try:
        r=pg.goto(url);print('status',r.status if r else None,'| corpo:',(pg.text_content('#x') if '/probe' not in url else pg.evaluate(EV)))
    except Exception as e:print('ERRO:',str(e).split('\n')[0][:160])
