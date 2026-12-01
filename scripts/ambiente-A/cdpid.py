import sys,json,urllib.request
from playwright.sync_api import sync_playwright
port=sys.argv[1]
v=json.load(urllib.request.urlopen(f'http://127.0.0.1:{port}/json/version'))
print('json/version Browser:',v.get('Browser'),'| UA:',v.get('User-Agent'))
with sync_playwright() as p:
    b=p.chromium.connect_over_cdp(f'http://127.0.0.1:{port}')
    print('browser.version:',b.version)
    for i in range(3):
        ctx=b.new_context();pg=ctx.new_page();pg.goto('http://127.0.0.1:8766/')
        print('pagina:',pg.evaluate("[navigator.userAgent.match(/Chrome\\/\\d+|Windows|Linux/g).join(' '),navigator.platform,navigator.hardwareConcurrency,navigator.deviceMemory,screen.width].join(' | ')"));ctx.close()
