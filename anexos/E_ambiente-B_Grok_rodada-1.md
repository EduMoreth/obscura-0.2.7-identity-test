# Anexo E. Ambiente B (Grok): relatório da primeira rodada, na íntegra

**Relatório de teste independente — Obscura 0.2.7**

**Data do teste:** 2026-11-29

**Ambiente:** Linux x86_64 (Debian 12 bookworm, kernel 6.12.8+), 2 vCPUs, 1.9 GiB RAM (~1.7 GiB disponível), acesso aberto à internet. Execução em diretório isolado (/tmp/obscura-test), sem credenciais ou dados pessoais.

**1. Ambiente, versões e hashes**

- **Obscura**: versão obscura 0.2.7 (coincide com a referência esperada).

- Binário obscura: 547f9d8a60048983f0e45c310f160d1239575af062af28e4f6755e361f8abcbf (coincide com a referência).

- Binário obscura-worker: 6956274a7e517666386493962866f95a39ace2f71d864ad2e3bac7640145c311.

- **Linha de base**: Chromium 153.0.8010.52 (Debian), executado com --headless=new --no-sandbox --disable-gpu quando necessário.

- **Playwright**: 1.65.1 (instalado localmente via npm).

Nenhum hash ou versão divergiu da referência esperada para 0.2.7.

**2. Resultados por parte**

**Parte 1 — Páginas locais**

Servidor Python http.server em 127.0.0.1:8765. Páginas criadas: static.html, js.html + data.json, form.html.

| **Item** | **Resultado medido** |
| --- | --- |
| Acesso a 127.0.0.1 sem opção | Bloqueado. Mensagem: “Access to private/internal IP address 127.0.0.1 is not allowed” / “Local/private network access is blocked by the SSRF guard”. |
| Liberação | Flag --allow-private-network (ou variável de ambiente OBSCURA_ALLOW_PRIVATE_NETWORK=1). Com a flag, o fetch funciona. |
| Página (b) sem --wait (6 execuções) | Título “JS Title”, h1 “JS H1”, div json “json-ok” e elemento <shadow-el> presentes em todas. Texto “timeout-ok” presente em **4/6** execuções (em 2 ficou “waiting”). |
| Página (b) com --wait 2 (6 execuções) | “timeout-ok” presente em **6/6**. Demais efeitos idênticos. |
| Shadow DOM no dump HTML | Elemento custom presente; conteúdo interno <b>shadow-ok</b> não aparece no HTML serializado (comportamento esperado para shadow DOM aberto). |

**Parte 2 — Desempenho**

1 execução de aquecimento + 10 medidas por combinação. Tempo de parede (segundos) e pico de PSS (kB) da árvore de processos (amostragem de /proc/*/smaps_rollup a cada 10 ms).

**Página (a) estática**

| **Ferramenta** | **Tempo mediana / mín / máx (s)** | **PSS mediana / mín / máx (kB)** | **Amostras por execução** |
| --- | --- | --- | --- |
| Obscura | 0.0159 / 0.0151 / 0.0163 | 25698 / 24147 / 27964 | 2 |
| Chromium | 1.125 / 1.002 / 1.247 | ~386000 / 380351 / 396346 | 36–40 |

**Página (b) JS**

| **Ferramenta** | **Tempo mediana / mín / máx (s)** | **PSS mediana / mín / máx (kB)** | **Amostras por execução** |
| --- | --- | --- | --- |
| Obscura | 0.173 / 0.171 / 0.522 | ~31300 / 31029 / 31760 | 16–50 |
| Chromium | 1.134 / 0.985 / 1.236 | ~388000 / 384150 / 391028 | 36–41 |

**Observação:** Amostragem curta demais para Obscura na página (a) (apenas 2 amostras de 10 ms). Demais casos tiveram amostragem adequada.

**Parte 3 — Compatibilidade Playwright**

obscura serve --port 9222 --allow-private-network. Conexão via chromium.connectOverCDP. Timeout de 8 s por passo. Versão Playwright 1.65.1.

| **Passo** | **Obscura** | **Chrome** | **Observação** |
| --- | --- | --- | --- |
| goto (status) | passou (200) | passou (200) |  |
| fill + click formulário | passou (“enviado:teste123”) | passou |  |
| clique botão no iframe | **falhou** (timeout, mesmo na repetição) | passou (“iframe-click-ok”) | Elemento resolvido, mas clique não completou no Obscura |
| evaluate("1+1") | passou (2) | passou |  |
| wait_for_function “timeout-ok” | passou | passou |  |
| localizador shadow DOM | passou (“shadow-ok”) | passou |  |
| screenshot | passou (~10 kB) | passou (~7 kB) |  |
| pdf | passou (~31 kB) | passou (~14 kB) |  |
| add_cookies + leitura | passou | passou |  |
| interceptação de rota (JSON) | passou (“intercepted-ok”) | passou |  |

**Parte 4 — Identidade declarada**

Servidor local de registro de cabeçalhos em 127.0.0.1:8766 + página de sonda (probe.html).

**Cabeçalhos HTTP**

| **Origem** | **User-Agent** | **sec-ch-ua-platform** | **Observação** |
| --- | --- | --- | --- |
| Obscura sem opções | Mozilla/5.0 (Windows NT 10.0; Win64; x64) … Chrome/143.0.0.0 | "Windows" |  |
| Obscura --stealth | Idêntico ao anterior | "Windows" | Sem diferença visível nos cabeçalhos |
| Chromium headless | Mozilla/5.0 (X11; Linux x86_64) … HeadlessChrome/153.0.0.0 | "Linux" |  |

**Propriedades da sonda** (valores observados; alguns variam entre execuções no Obscura)

| **Propriedade** | **Obscura sem opções** | **Obscura ****--stealth** | **Chromium** |
| --- | --- | --- | --- |
| navigator.userAgent | Chrome/143 Windows | Chrome/143 Windows | HeadlessChrome/153 Linux |
| webdriver | false | false | false |
| userAgentData.brands | Google Chrome 143, Chromium 143, Not A(Brand 24) | Idêntico | Chromium 153, Not_A Brand 8 |
| platform | Win32 | Win32 | Linux x86_64 |
| languages | ["en-US","en"] | ["en-US","en"] | ["en-US","en"] |
| plugins.length | 5 | 5 | 5 |
| hardwareConcurrency | 8–16 (variável) | 12–16 (variável) | 2 |
| deviceMemory | 1–2 | 2 | 2 |
| screen | 1920×1080 ou 3840×2160 (variável) | 1366×768 ou 3840×2160 (variável) | 800×600 |
| typeof window.chrome | "object" | "object" | "object" |
| WebGL vendor | "no-webgl" | "no-webgl" | Google Inc. (SwiftShader) |
| timezone | Europe/Berlin | Europe/Berlin | UTC |

- Sem nenhuma opção o Obscura se identifica como navegador comum (Chrome Windows, webdriver=false), não como automação.

- Com --stealth os cabeçalhos permanecem iguais; alguns valores de fingerprint (screen, hardwareConcurrency, deviceMemory) mudam entre execuções.

- Opção para respeitar robots.txt: --obey-robots (global para fetch/scrape). **Desligada por padrão** (é necessário passar a flag explicitamente).

**Parte 5 — Rede aberta**

**Detectores** (fetch --dump text --wait 8)

- **bot.sannysoft.com** (com e sem --stealth): WebDriver “missing (passed)”, Chrome “present (passed)”, Plugins 5 “passed”, Languages ok. Itens em alerta/reprovação observáveis: WebGL Vendor/Renderer “Canvas has no webgl context”, Broken Image Dimensions “0x0”, Permissions “prompt”. Nenhum IP/provedor identificado no texto extraído.

- **bot.incolumitas.com** (com e sem --stealth): “webdriverPresent”: “OK”. Behavioral Score permaneceu “...” (não preenchido no dump de texto). Nenhum IP/provedor ou classificação final de bot extraído do texto.

- **tls.peet.ws/api/clean**

| **Origem** | **ja3_hash** | **ja4** | **http_version** |
| --- | --- | --- | --- |
| Obscura sem opções | 08a8b18b2056f12f599c15446e42de9e | t13d1011h1_61a7ad8aa9b6_3fcd1a44f3e3 | HTTP/1.1 |
| Obscura --stealth | b90807e8d29a03ae25433ba72db29ac8 | t13d1011h1_61a7ad8aa9b6_3fcd1a44f3e3 | HTTP/1.1 |
| Chromium headless | 84a65761afeb15a34a248dc8aa47c288 | t13d1517h2_8daaf6152771_cb7bf5808d99 | h2 |

JA4 do Obscura **não muda** com --stealth e **não coincide** com o do Chromium. O ja3_hash muda com --stealth.

**Tempos de fetch** (3 execuções, tempo de parede em segundos; Obscura com --wait 8)

| **Site** | **Obscura** | **Obscura ****--stealth** | **Chromium** |
| --- | --- | --- | --- |
| https://example.com/ | 8.048, 8.068, 8.045 | 8.047, 8.045, 8.047 | 1.110, 1.019, 1.237 |
| https://news.ycombinator.com/ | 8.662, 8.639, 8.611 | 8.629, 8.642, 8.626 | 1.414, 1.358, 1.282 |
| https://moreth.ai/ | 8.291, 8.330, 8.264 | 8.247, 8.254, 8.234 | 1.499, 1.514, 1.421 |
| https://brainlegal.ai/ | 8.473, 8.365, 8.405 | 8.373, 8.373, 8.389 | 1.865, 1.721, 1.802 |

**3. O que não foi executado e por quê**

Nada. Todas as partes especificadas foram executadas no ambiente disponível. O clique no iframe via Playwright falhou consistentemente no Obscura (registrado como falha, não como “não executado”).

**4. Divergências entre a ajuda do programa e o observado**

- A ajuda descreve --stealth como “Enable stealth mode (consistent browser fingerprint, and with the stealth build feature, TLS impersonation plus tracker blocking)”. Observado: o fingerprint não é estável entre execuções (screen, hardwareConcurrency, deviceMemory variam); o JA4 permanece idêntico com/sem a flag e difere do Chromium; WebGL está ausente em ambos os modos.

- Acesso a endereços privados é bloqueado por padrão (documentado na ajuda e confirmado experimentalmente).

- --obey-robots existe e está desligado por padrão (confirmado).

**5. Fato medido vs inferência**

Todos os valores acima são fatos medidos (saídas de comandos, hashes, tempos, dumps de texto/HTML, resultados de Playwright).

Nenhuma inferência foi feita sobre eficácia anti-detecção além do que os dumps de texto dos sites listados mostraram. A ausência de WebGL e a variação de fingerprint foram observadas diretamente.

**6. Comandos e scripts usados (repetibilidade)**

Diretório de trabalho: /tmp/obscura-test.

**Download e verificação:**

```bash
curl -L -o obscura-x86_64-linux.tar.gz https://github.com/h4ckf0r0day/obscura/releases/latest/download/obscura-x86_64-linux.tar.gz
tar -xzf obscura-x86_64-linux.tar.gz
sha256sum obscura obscura-worker
./obscura --version
```

**Servidor local:**

```bash
cd www && python3 -m http.server 8765 --bind 127.0.0.1
```

**Medição de desempenho** (script measure.py que amostra PSS da árvore a cada 10 ms):

```bash
python3 measure.py ./obscura fetch URL --dump html --allow-private-network --quiet
python3 measure.py chromium --headless=new --no-sandbox --disable-gpu --disable-dev-shm-usage --dump-dom URL
```

**Playwright:**

```bash
./obscura serve --port 9222 --allow-private-network
# Script Node usando chromium.connectOverCDP('ws://127.0.0.1:9222') com os passos listados e timeout 8000 ms
```

**Cabeçalhos:** servidor Python simples que grava dict(self.headers) em /tmp/headers.json.

**Sonda:** página probe.html que serializa as propriedades pedidas em JSON.

**Tempos de rede:** laço bash com date +%s.%N antes/depois de cada obscura fetch ... --wait 8 e chromium --dump-dom.

*Fim do relatório. Todos os valores são medições diretas realizadas no ambiente descrito.*
