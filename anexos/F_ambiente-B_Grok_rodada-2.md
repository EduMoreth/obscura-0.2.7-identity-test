# Anexo F. Ambiente B (Grok): relatório da segunda rodada, na íntegra

**Relatório de teste técnico independente — Obscura 0.2.7 (Linux x86_64)**

**Ambiente e hashes (fato medido)**

- Versão: obscura 0.2.7 (./obscura --version)

- SHA256 do binário obscura: 547f9d8a60048983f0e45c310f160d1239575af062af28e4f6755e361f8abcbf (coincide com o esperado)

- vCPUs: 2

- RAM: 1.9 Gi total

- Variável TZ: vazia/não definida

- HTTPS: conexão direta. Emissor do certificado público de example.com é C = US, O = SSL Corporation, CN = Cloudflare TLS Issuing ECC CA 3. Confirmação de ausência de proxy terminador de TLS no ambiente: ja4 de https://tls.peet.ws/api/clean difere entre curl (t13d3112h2_e8f1e7e78f70_b26ce05bbdd6) e Chromium (t13d1517h2_8daaf6152771_cb7bf5808d99).

**T1. Bloqueio de rastreadores (fato medido)**

Página local http://127.0.0.1:8080/test.html com os seis <script src> HTTPS. Proxy HTTP local (porta distinta por modo) que registra a primeira linha e responde 502 em CONNECT; encaminha apenas o host local. Comando: obscura --allow-private-network --proxy http://127.0.0.1:PORTA fetch URL --wait 3 (3× sem --stealth, 3× com --stealth).

| **Domínio** | **Sem --stealth** | **Com --stealth** |
| --- | --- | --- |
| www.google-analytics.com | 3/3 | 0/3 |
| www.googletagmanager.com | 3/3 | 0/3 |
| connect.facebook.net | 3/3 | 3/3 |
| static.doubleclick.net | 3/3 | 0/3 |
| example.com | 3/3 | 3/3 |
| cdn.jsdelivr.net | 3/3 | 3/3 |

**T2. Distribuição do fingerprint (fato medido)**

30 processos novos sem --stealth e 30 com --stealth. Valores de navigator.hardwareConcurrency, navigator.deviceMemory e screen.width via página local que serializa o JSON.

**Sem --stealth**

- hardwareConcurrency: {2:7, 4:5, 6:4, 8:4, 12:4, 16:6}

- deviceMemory: {0.25:4, 0.5:3, 1:7, 2:7, 4:6, 8:3}

- screen.width: {1280:3, 1366:3, 1440:4, 1680:4, 1920:5, 2560:5, 3840:6}

**Com --stealth**

- hardwareConcurrency: {2:4, 4:6, 6:7, 8:3, 12:5, 16:5}

- deviceMemory: {0.25:5, 0.5:5, 1:6, 2:6, 4:4, 8:4}

- screen.width: {1280:3, 1366:4, 1440:3, 1536:3, 1680:1, 1920:7, 2560:2, 3840:7}

Conjuntos de valores distintos de hardwareConcurrency e deviceMemory são iguais entre os modos. Conjunto de screen.width difere (stealth incluiu 1536, ausente nas 30 amostras sem stealth).

**T3. Fuso horário (fato medido)**

Intl.DateTimeFormat().resolvedOptions().timeZone via página local:

- TZ removida/não definida: Europe/Berlin

- TZ=Asia/Tokyo: Asia/Tokyo

- TZ=America/Sao_Paulo: America/Sao_Paulo

**T4. Identidade no modo servidor (fato medido + limitação)**

obscura serve (com e sem --stealth):

- /json/version (ambos os modos):

Browser: Chrome/145.0.0.0

User-Agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36

- Cabeçalho User-Agent recebido por servidor HTTP local (via Target.createTarget + navegação):

Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36 (ambos os modos)

- navigator.userAgent e navigator.platform dentro da página do serve: **não executado** (Runtime.evaluate retornou erro CDP “No page” / “No page for session” nas sessões de página testadas).

**T5. Tempo e TLS em rede direta (fato medido)**

Chromium headless disponível (chromium --headless=new --no-sandbox --dump-dom; binário chrome não presente). Conexão direta confirmada (ja4 distintos entre curl e Chromium). 5 execuções intercaladas por URL de obscura fetch URL --dump html, o mesmo com --stealth, e Chromium. Tempo de parede (s) e tamanho (bytes) da saída:

**https://example.com/**

- obscura: tempos [0.045, 0.040, 0.049, 0.047, 0.045] tamanhos [2375, 2375, 2375, 2375, 2375]

- obscura --stealth: [0.045, 0.044, 0.042, 0.054, 0.041] / [2375×5]

- chromium: [0.986, 0.989, 1.005, 0.943, 1.063] / [2375×5]

**https://news.ycombinator.com/**

- obscura: [0.613, 0.592, 0.608, 0.579, 0.555] / [32369×5]

- obscura --stealth: [0.590, 0.612, 0.606, 0.608, 0.590] / [32369×5]

- chromium: [1.544, 1.311, 1.334, 1.300, 1.297] / [32353, 32353, 32353, 32353, 1632]

(run 5: 1632 bytes — primeiros 300 caracteres: <html><head>\n  <link rel="stylesheet" type="text/css" href="/news.css">\n  <link rel="icon" href="/y18.svg">\n  <title>Hacker News</title>\n</head>\n<body>\n  <center>\n    <table border="0" cellpadding="0" cellspacing="0" width="85%" bgcolor="#f6f6ef">\n      <tbody><tr>\n        <td bgcolor="#ff6600">\n   )

**https://moreth.ai/**

- obscura: [0.600, 0.496, 0.487, 0.511, 0.501] / [68190×5]

- obscura --stealth: [0.453, 0.591, 0.462, 0.460, 0.469] / [68190×5]

- chromium: [1.551, 1.407, 1.678, 1.621, 1.612] / [67990, 67990, 67990, 67990, 67668]

**https://brainlegal.ai/**

- obscura: [0.650, 0.578, 0.578, 0.565, 0.584] / [65203×5]

- obscura --stealth: [0.578, 0.675, 0.568, 0.542, 0.764] / [65203×5]

- chromium: [1.966, 1.756, 1.900, 1.872, 1.768] / [64528×5]

**https://pt.wikipedia.org/wiki/Lei_Geral_de_Prote%C3%A7%C3%A3o_de_Dados_Pessoais**

- obscura: [2.146, 1.780, 1.778, 2.138, 1.925] / [493465, 493466, 493466, 493826, 493481]

- obscura --stealth: [2.453, 2.026, 0.532, 1.711, 2.652] / [493823, 493481, 326262, 493466, 493722]

- chromium: [1.907, 1.995, 1.908, 2.144, 1.217] / [392275, 326434, 392275, 476330, 3560]

(run 5 chromium: 3560 bytes — primeiros 300 caracteres: <!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8">\n<title>Wikimedia Error</title>\n<style>\n* { margin: 0; padding: 0; }\nbody { display: flex; flex-direction: column; min-height: 100vh; background: #fff; font: 14px/22px system-ui, -apple-system, 'Segoe UI', Roboto, Lato, Helvetica, Arial, sa)

Tamanhos diferem >20% em runs pontuais (HN chromium run 5; Wikipedia vários runs, incluindo páginas de erro Wikimedia).

**https://tls.peet.ws/api/clean** (ja4 e http_version):

- obscura: ja4=t13d1011h1_61a7ad8aa9b6_3fcd1a44f3e3 http_version=HTTP/1.1

- obscura --stealth: ja4=t13d1011h1_61a7ad8aa9b6_3fcd1a44f3e3 http_version=HTTP/1.1

- chromium: ja4=t13d1517h2_8daaf6152771_cb7bf5808d99 http_version=h2

**Não executado**

- navigator.userAgent / navigator.platform via CDP no modo serve (erro de sessão de página “No page”)

**Fato versus inferência**

Todo o conteúdo acima é fato medido diretamente (hashes, saídas de comando, logs de proxy, contagens de CONNECT, serializações JSON, tempos de parede, tamanhos de saída, respostas /json/version, cabeçalhos, valores de timezone, ja4). Nenhuma estimativa ou avaliação externa foi usada. O proxy local de T1 foi ajustado para encaminhar apenas o host local (sem isso a página não era parseada); isso não altera os CONNECT externos. O binário chrome não existe; usou-se chromium --headless=new --no-sandbox.

**Scripts e comandos usados**

- Download/extração/verificação de hash do release oficial.

- Página local servida por python3 -m http.server 8080.

- Proxy Python (/tmp/proxy.py) que registra primeira linha e responde 502 em CONNECT (encaminha apenas 127.0.0.1:8080).

- Laços de obscura ... fetch ... --wait 3 (T1) e --dump text (T2/T3).

- obscura serve + cliente CDP mínimo em Python (handshake WebSocket + Target.createTarget) para T4.

- Script /tmp/t5_measure.sh para medições de tempo/tamanho de T5; openssl s_client e curl/chromium em tls.peet.ws para ja4.

- nproc, free, echo $TZ para ambiente.
