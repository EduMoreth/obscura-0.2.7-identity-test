# Anexo C. Ambiente A (Claude): medições, séries disponíveis e notas do executor

**Errata e esclarecimentos (acrescentados depois das revisões)**

O texto das rodadas, mais abaixo, é mantido como foi escrito. Estas notas prevalecem sobre ele. Onde se indica "transcrição do autor", o valor vem do registro de execução do ensaio do ambiente A e não tem outra cópia neste documento.

**Unidades e memória**

- Nas tabelas locais produzidas pelo coletor measure.py (Anexo D), a unidade é MiB: o roteiro divide por 1.024 os valores que /proc/PID/smaps_rollup rotula como "kB" e que são, na prática, KiB. Onde o texto traz "MB" nessas tabelas, leia-se MiB.

- Leitura do modo servidor: Pss 65.199 KiB, isto é, cerca de 63,7 MiB ou 66,8 MB. O texto original traz "cerca de 65 MB", aproximação com unidade ambígua. Leitura única, feita diretamente em /proc, e não pelo measure.py.

- "8 GB" corresponde a 8.023 MiB informados por free -m (7,83 GiB).

- "Captura de tela: 1,39 MB" é tamanho de arquivo, e não memória.

**Séries locais de memória e tempo (transcrição do autor)**

Na tabela local da primeira rodada, as faixas sob o rótulo "mediana" reúnem as medianas de duas séries de 10 execuções cada. Saídas do measure.py:

- Série 1. Obscura, página estática: mediana 21 ms (mín. 12, máx. 21); PSS mediana 27,3 MiB (máx. 29,8). Chrome, estática: 420 ms (394 a 459); 293,2 MiB (máx. 295,6). Obscura, JavaScript: 178 ms (176 a 522); 31,0 MiB (máx. 31,4). Chrome, JavaScript: 415 ms (401 a 450); 295,4 MiB (máx. 297,4).

- Série 2 (só as medianas foram preservadas). Obscura, estática: 10 ms; mediana de PSS registrada de 0,1 MiB, coleta insuficiente para caracterizar o pico do navegador. Chrome, estática: 349 ms; 297,8 MiB. Obscura, JavaScript: 177 ms; 31,1 MiB. Chrome, JavaScript: 401 ms; 297,8 MiB.

- Uma terceira série foi descartada porque o servidor local estava desligado.

- As dez observações individuais de cada série não foram preservadas. O measure.py soma os processos do mesmo grupo de processos e faz uma pausa de 10 ms depois de cada varredura; o Chrome foi executado com um diretório de perfil reaproveitado entre as execuções (/tmp/cprof).

**Sondas de identidade da primeira rodada (transcrição do autor)**

- Comandos: obscura --allow-private-network fetch http://127.0.0.1:8765/probe.html --dump text (e o mesmo com --stealth); google-chrome --headless=new --no-sandbox --disable-gpu --virtual-time-budget=3000 --dump-dom, na mesma página. Para os cabeçalhos: obscura --allow-private-network fetch em um servidor local que grava os cabeçalhos (hdr.py).

- Obscura sem --stealth: userAgent Chrome/143.0.0.0 em Windows NT 10.0; webdriver false; platform Win32; languages en-US,en; plugins 5; hardwareConcurrency 6; deviceMemory 0.25; screen 3840x2160x24; webgl "no-webgl"; comprimento do data URL do canvas 240326; fuso America/Sao_Paulo (o ambiente tinha TZ=America/Sao_Paulo).

- Obscura com --stealth: iguais, exceto hardwareConcurrency 16 e screen 1280x720x24.

- Chrome: userAgent HeadlessChrome/153.0.0.0 em X11 Linux x86_64; webdriver false; platform Linux x86_64; languages en-US; plugins 5; hardwareConcurrency 2; deviceMemory 8; screen 800x600x24; webgl "no-webgl"; comprimento do data URL do canvas 2590; fuso America/Sao_Paulo.

- Cabeçalhos do Obscura (iguais com e sem --stealth): sec-ch-ua "Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"; sec-ch-ua-mobile ?0; sec-ch-ua-platform "Windows"; user-agent Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36; accept-language en-US,en;q=0.9; accept-encoding gzip,deflate,br.

**Correções de conteúdo**

- "--stealth mudou: resolução de tela, núcleos, bateria, hash de canvas": afirmação retirada. Houve variação de tela e de núcleos entre processos nos dois modos; quanto ao canvas, os dados publicados não permitem caracterizar sua variação nem atribuí-la à opção. A frase da segunda rodada "esses valores variam a cada processo" deve ser lida com esse limite. "Bateria" e "hash de canvas" foram lidos no texto devolvido por bot.sannysoft.com em duas execuções distintas; não houve comparação controlada dessas duas propriedades, e a sonda local registra apenas o comprimento do data URL do canvas, que foi igual nos dois modos. Nenhum efeito causal da opção sobre elas foi demonstrado.

- "bot.sannysoft.com: todos os itens ok/passed ... Igual com e sem --stealth": no texto capturado houve itens aprovados, um alerta de codecs e a ausência de contexto WebGL; as classes visuais de cada item não foram preservadas. "Igual" refere-se à lista de itens aprovados e de alertas, e não a todos os valores exibidos.

- "arh.antoinevastel.com: fora do ar (502)": leia-se que a tentativa de acesso retornou 502 no ambiente A.

- "Acesso a 127.0.0.1 ... liberado só com --allow-private-network": o acesso foi liberado no ensaio com essa opção; a ajuda documenta também uma variável de ambiente equivalente, não testada.

- "Com --wait 2: capturou": segundo o registro do autor, foi uma única tentativa. O relatório da rodada não informa o número, e o comando foi digitado na sessão, sem roteiro anexado.

- Tempos da primeira rodada no Railway: segundo o autor, os tempos de carregamento foram medidos sem a opção --wait, e só as consultas às páginas de teste de detecção usaram --wait 8. O código dessa função e os registros do serviço foram apagados e não podem ser conferidos.

- Página externa, primeira rodada (transcrição do autor): o texto devolvido por bot.sannysoft.com ao Obscura, sem a liberação de endereços locais e sem o modo furtivo, continha "User Agent (Old) Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36" e, no bloco de dados coletados, "platform": "Win32". São valores lidos por JavaScript na página.

- "JA3 difere só na ordem das extensões": os hashes JA3 diferiram entre conexões; os registros publicados não isolam o componente que mudou nem um efeito da opção. Valores de ja3_hash do Obscura em A: primeira rodada, d0b20fb1c69628e19e3938ec0716179d (sem a opção) e 75200fa1a21f100d03d374b47b1f86f0 (com); segunda rodada, 841c23352f4aaea4aae41499458a3d5f (sem) e dcc50d6e6528f6d52137d4bc9ab6355f (com).

- "Terceiro ambiente com o mesmo valor", na segunda rodada, não se refere a um terceiro ambiente. O mesmo JA4 foi relatado em dois serviços do ambiente A (um por rodada, cada um com e sem a opção) e nos relatórios das duas rodadas do ambiente B. O Chrome foi medido uma vez em A. O ambiente C não forneceu observação atribuível ao executável.

- "TLS direto": a ausência de intermediário na rota de rede do ambiente A não foi documentada (não há registro do certificado recebido).

- "A parte de fingerprint do --stealth não está sendo aplicada (fetch e serve)": os valores observados não reproduziram a restrição sugerida pelo trecho de código transcrito; o ensaio não determinou a implementação acionada em cada modo. O artigo não adota essa inferência.

- A primeira rodada concluiu que o fuso do sistema era exposto. A segunda corrigiu: sem a variável TZ, o programa declara Europe/Berlin, valor que a documentação do projeto indica como padrão.

- O pacote testado é o padrão, que, segundo o README da versão, não inclui o transporte furtivo. A primeira rodada trata isso como hipótese; é fato documentado pelo projeto.

- "O Chrome devolve no evento de carga" (segunda rodada, ressalva 2): o comando entrega o DOM serializado; o experimento não determinou o instante exato em relação ao evento de carga.

**Teste do Obscura 0.2.7 (29/11/2026) - dados brutos**

Binário: release oficial obscura-x86_64-linux.tar.gz

sha256 obscura: 547f9d8a60048983f0e45c310f160d1239575af062af28e4f6755e361f8abcbf

sha256 obscura-worker: 6956274a7e517666386493962866f95a39ace2f71d864ad2e3bac7640145c311

Comparação: Google Chrome for Testing 153.0.8010.12 (--headless=new), Playwright 1.63.0

**Local (2 vCPU, 8 GB, páginas locais, 10 execuções, mediana)**

| **Caso** | **Tempo** | **Memória pico (PSS, árvore de processos)** |
| --- | --- | --- |
| Obscura, página estática | 10 a 21 ms | ~27 MB (amostragem falha em execuções muito curtas) |
| Chrome, página estática | 349 a 420 ms | 293 a 298 MB |
| Obscura, página com JS | 177 a 178 ms | 31 MB |
| Chrome, página com JS | 401 a 415 ms | 295 a 298 MB |

Obscura em modo servidor (serve), após roteiro Playwright: ~65 MB.

**Playwright (mesmo roteiro, 10 passos)**

Obscura via CDP: 9/10. Falhou: clique em botão dentro de iframe (timeout 8 s, reproduzido 2x).

Chrome: 10/10.

Passaram no Obscura: goto, fill+click em formulário, evaluate, wait_for_function, shadow DOM, screenshot (1,39 MB), PDF, cookies, interceptação de rota.

**Conteúdo tardio (setTimeout de 500 ms), fetch padrão**

Obscura: capturou em 2 de 6 execuções. Com --wait 2: capturou.

Chrome --dump-dom sem espera: 0 de 3.

**Identidade declarada (sem --stealth)**

UA: Chrome/143 em Windows 10; sec-ch-ua "Google Chrome";v="143"; navigator.webdriver=false; platform Win32.

Chrome real instalado na máquina de teste: 153 (declara HeadlessChrome/153 e Linux).

Inconsistências observadas: deviceMemory 0.25; fuso horário do host exposto; sem contexto WebGL.

--stealth mudou: resolução de tela, núcleos, bateria, hash de canvas. Não mudou: UA, cabeçalhos HTTP.

SSRF: acesso a 127.0.0.1 bloqueado por padrão; liberado só com --allow-private-network.

--obey-robots existe, mas é opcional (desligado por padrão).

**Railway (projeto isolado, saída por Singapura, IP AS400940 Railway)**

Tempos de fetch (3 execuções, ms), sem / com --stealth:

- example.com: 69,66,59 / 64,74,75

- pt.wikipedia.org (LGPD): 6295,3994,3440 / 2401,2147,2360

- news.ycombinator.com: 1632,1403,1410 / 1412,1579,1542

- planalto.gov.br (L13709): 7309,6347,20978 / 6394,6276,5209 (fetch simples do Bun falhou nesse site)

- moreth.ai: 1657,1345,1317 / 1297,1450,1690

- brainlegal.ai: 4089,2322,2800 / 2563,2846,2604

Sem Chrome nesse ambiente: não há comparação de tempo em sites reais.

Detectores públicos de teste:

- bot.sannysoft.com: todos os itens "ok/passed"; VIDEO_CODECS WARN; "Canvas has no webgl context". Igual com e sem --stealth.

- bot.incolumitas.com: testes novos 5/5 OK; fpscanner: WEBDRIVER FAIL, VIDEO_CODECS WARN, demais OK. Página identificou IP como Railway (datacenter). Pontuação comportamental não calculada.

- arh.antoinevastel.com: fora do ar (502).

- tls.peet.ws: JA4 t13d1011h1_61a7ad8aa9b6_3fcd1a44f3e3 idêntico com e sem --stealth; HTTP/1.1; sem impressão HTTP/2. JA3 difere só na ordem das extensões.

**Não testado**

Cloudflare, DataDome e outros anti-bot comerciais; sites de terceiros com proteção; binário compilado com a feature stealth; carga em escala; qualidade visual do screenshot.

**Segunda rodada (29/11/2026) - fechamento dos pontos em aberto**

**Correções à primeira rodada**

- Fuso horário: NÃO é vazamento do host. Sem a variável TZ, o Obscura declara Europe/Berlin (valor embutido no binário); com TZ definida, segue a variável (teste: TZ=Asia/Tokyo -> Asia/Tokyo). Meu ambiente tinha TZ=America/Sao_Paulo.

- "--stealth mudou tela, núcleos, canvas": atribuição errada. Esses valores variam a cada processo nos dois modos.

**Bloqueio de rastreadores (página local + proxy local registrando pedidos, 3 execuções por modo)**

| **Domínio pedido** | **Sem --stealth** | **Com --stealth** |
| --- | --- | --- |
| www.google-analytics.com | 3/3 | 0/3 (bloqueado) |
| www.googletagmanager.com | 3/3 | 0/3 (bloqueado) |
| static.doubleclick.net | 3/3 | 0/3 (bloqueado) |
| connect.facebook.net | 3/3 | 3/3 (NÃO bloqueado) |
| example.com (controle) | 3/3 | 3/3 |
| cdn.jsdelivr.net (controle) | 3/3 | 3/3 |

O binário contém a mensagem "Stealth mode enabled (tracker blocking)".

**Fingerprint: 20 processos por modo (núcleos, memória GB, largura de tela)**

Sem --stealth: núcleos {2,4,6,8,12,16}; memória {0.25,0.5,1,2,4,8}; telas variadas.

Com --stealth: núcleos {2,4,6,8,12}; memória {0.25,1,2,4,8}; telas variadas.

Trecho de código embutido no binário: hwValues = __obscura_stealth ? [4,6,8,12,16] : [2,4,6,8,12,16] e memValues = __obscura_stealth ? [4,8] : [0.25,0.5,1,2,4,8].

Observado com --stealth: 2 núcleos (6 de 20) e memória fora de {4,8} (11 de 20). Inferência: a parte de fingerprint do --stealth não está sendo aplicada (fetch e serve).

**Identidade no modo servidor (serve), com e sem --stealth**

/json/version (visto pela ferramenta de automação): Chrome/145.0.0.0, X11 Linux x86_64.

Página e cabeçalho HTTP (vistos pelo site): Chrome/143, Windows, Win32.

Réplica do achado do GPT. A incoerência é visível ao cliente CDP, não ao site.

**Railway, serviço obscura-vs-chrome (imagem Playwright 1.63, Chrome for Testing 153.0.8010.12, Singapura, host compartilhado de 32 vCPU)**

Tempo de parede, 5 execuções intercaladas, sem --wait. Obscura: fetch --dump html. Chrome: --headless=new --dump-dom.

| **Site** | **Obscura (ms)** | **Obscura --stealth (ms)** | **Chrome (ms)** | **Mediana Obscura / Chrome** |
| --- | --- | --- | --- | --- |
| example.com | 53,54,48,56,48 | 47,65,46,65,63 | 610,593,614,600,643 | 53 / 610 |
| news.ycombinator.com | 1419,1458,1451,1425,1444 | 1436,1454,1427,1605,1417 | 1660,1592,1667,1579,1617 | 1444 / 1617 (ver ressalva) |
| moreth.ai | 1277,1334,1437,1493,1259 | 1322,1496,1300,1320,1279 | 1216,1143,1639,1202,1136 | 1334 / 1202 |
| brainlegal.ai | 2287,2473,2656,2290,2297 | 2342,2275,2531,2750,2413 | 1638,1604,1506,1520,1665 | 2297 / 1604 |
| pt.wikipedia.org (LGPD) | 1598,1742,1603,1475,1617 | 1622,1543,1480,1538,1618 | 863,780,777,836,786 | 1603 / 786 |

Tamanho do HTML devolvido (bytes), Obscura / Chrome: example 2375/2375; HN 32441/1632; moreth.ai 68190/68095; brainlegal.ai 65203/65203; Wikipedia 493466/493553.

Ressalvas: (1) no Hacker News o Chrome recebeu só 1.632 bytes; conteúdo não inspecionado, comparação de tempo inválida nesse site. (2) Os critérios de parada diferem: o Obscura espera a página "assentar" (até 5 s), o Chrome devolve no evento de carga.

TLS direto (tls.peet.ws):

- Obscura: ja4 t13d1011h1_61a7ad8aa9b6_3fcd1a44f3e3, HTTP/1.1 (igual com --stealth; terceiro ambiente com o mesmo valor)

- Chrome 153: ja4 t13d1518h2_8daaf6152771_4980c97edce0, h2

**Terceira rodada (29/11/2026) - testes complementares, só no ambiente A**

Executável oficial padrão, versão 0.2.7 (mesmo hash). Servidor HTTP local registrando caminho e cabeçalhos de cada pedido (roteiro srv3.py). Todas as execuções com --allow-private-network.

**T6. Efeito de --user-agent "MorethBot/1.0 (+https://moreth.ai)" sobre os demais campos**

| **Campo** | **Sem a opção** | **Com a opção (fetch, global ou no subcomando; serve; com ou sem --stealth)** |
| --- | --- | --- |
| Cabeçalho User-Agent | Chrome/143, Windows | MorethBot/1.0 (+https://moreth.ai) |
| navigator.userAgent | Chrome/143, Windows | MorethBot/1.0 (+https://moreth.ai) |
| navigator.appVersion | 5.0 (Windows NT 10.0 ...) Chrome/143 | MorethBot/1.0 (+https://moreth.ai) |
| Cabeçalho sec-ch-ua | "Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24" | "Not:A-Brand";v="99", "Google Chrome";v="145", "Chromium";v="145" |
| Cabeçalho sec-ch-ua-platform | "Windows" | "Linux" |
| navigator.userAgentData.brands | Google Chrome 143, Chromium 143 | Google Chrome 145, Chromium 145 |
| navigator.userAgentData.platform | Windows | Windows |
| navigator.platform | Win32 | Win32 |
| navigator.webdriver | false | false |

Oito execuções ao todo. Quatro variantes em fetch (uma execução cada) e uma em serve leram os cabeçalhos e os campos de JavaScript; outras três, em fetch, leram somente os cabeçalhos. Não houve divergência entre as execuções nos campos lidos em cada uma. Em fetch, os campos de JavaScript foram lidos por uma expressão passada na linha de comando (opção -e), reproduzida no Anexo D; a página probe.html, sozinha, não lê navigator.appVersion nem navigator.userAgentData.platform. Em serve, a leitura foi feita pelo roteiro srvnav.py, que não inclui navigator.appVersion: o valor desse campo vem só das execuções em fetch.

Leitura: a opção troca o identificador principal, mas os campos auxiliares continuam declarando Google Chrome (agora na versão 145), e passam a divergir entre si quanto ao sistema (cabeçalho: Linux; JavaScript: Windows).

**T7. Opção --obey-robots por modo (robots.txt local com "Disallow: /disallowed/")**

| **Modo** | **Sem a opção** | **Com --obey-robots** |
| --- | --- | --- |
| fetch | não pediu /robots.txt; acessou /disallowed/ | pediu /robots.txt; não acessou; erro "Blocked by robots.txt" (4 de 4) |
| scrape | não pediu /robots.txt; acessou /disallowed/ | pediu /robots.txt; não acessou (1 de 1) |
| serve (navegação por Playwright via CDP) | não pediu /robots.txt; acessou /disallowed/ | NÃO pediu /robots.txt; acessou /disallowed/ (4 de 4) |
| mcp | não testado | não testado |

Sem a opção, houve uma execução por modo (em serve, uma navegação à página proibida e uma à permitida). A ajuda do programa e a referência de linha de comando dizem que a opção se aplica a fetch e scrape. O README da versão lista a opção na tabela do modo serve.
