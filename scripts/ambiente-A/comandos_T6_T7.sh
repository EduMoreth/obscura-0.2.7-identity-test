UA="MorethBot/1.0 (+https://moreth.ai)"; B=http://127.0.0.1:8790
EV="JSON.stringify({ua:navigator.userAgent,brands:navigator.userAgentData?navigator.userAgentData.brands.map(b=>b.brand+' '+b.version).join(', '):null,uadPlatform:navigator.userAgentData?navigator.userAgentData.platform:null,platform:navigator.platform,appVersion:navigator.appVersion,webdriver:navigator.webdriver})"
# T6, fetch
obscura --allow-private-network fetch $B/probe -e "$EV"
obscura --allow-private-network --user-agent "$UA" fetch $B/probe -e "$EV"
obscura --allow-private-network fetch $B/probe --user-agent "$UA" -e "$EV"
obscura --allow-private-network --stealth --user-agent "$UA" fetch $B/probe -e "$EV"
# T6, serve
obscura --allow-private-network --user-agent "$UA" serve --port 9555   # depois: python3 srvnav.py 9555 $B/probe
# T6, repeticoes so de cabecalhos (3x)
obscura --allow-private-network --user-agent "$UA" fetch $B/probe?uN
# T7
obscura --allow-private-network fetch $B/disallowed/a --dump text
obscura --allow-private-network --obey-robots fetch $B/disallowed/a --dump text      # mais 3 repeticoes
obscura --allow-private-network scrape $B/disallowed/b --eval "document.body.innerText" --format json
obscura --allow-private-network --obey-robots scrape $B/disallowed/b --eval "document.body.innerText" --format json
obscura --allow-private-network [--obey-robots] serve --port 9556   # depois: python3 srvnav.py 9556 $B/disallowed/c e $B/allowed/c; com a opcao, mais 3 repeticoes
