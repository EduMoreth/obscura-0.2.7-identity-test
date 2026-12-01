# Anexo G. Ambiente C (GPT): relatório da primeira rodada, na íntegra

**Obscura 0.2.7 — teste técnico independente**

Data: 29/11/2026. Os logs brutos usam UTC. Somente execução própria; nenhuma avaliação de terceiros ou número de README foi utilizado.

**A versão 0.2.7 e o SHA-256 do executável `obscura` correspondem à referência fornecida.** A comparação funcional e de desempenho com Chrome ficou não executada: o processo abortou antes de navegar, devido ao bloqueio de sockets Unix neste ambiente. Os resultados de TLS remotos foram recebidos por um proxy que termina TLS; não são uma medição direta do ClientHello do Obscura.

**1. Ambiente, versões e hashes**

| **Item** | **Medida / observação** |
| --- | --- |
| Sistema | Linux x86_64; kernel 6.18.57 |
| vCPUs | 9 online; 9 disponíveis na afinidade |
| RAM total | 10,206,472 KiB = 9.733650 GiB |
| Limite de cgroup | Arquivos cpu.max, memory.max e cpuset.cpus.effective não expostos; não executado o registro de quotas por cgroup |
| Usuário de execução | UID 1000 |
| Obscura --version | obscura 0.2.7 |
| Chrome --version | Google Chrome 158.0.8127.88 |
| Playwright | 1.62.0 |
| Internet | Acesso HTTPS observado através do proxy gerenciado do ambiente. Acesso direto/aberto: não executado; a rede do ambiente é restrita e encaminhada pelo proxy. |
| Isolamento | bubblewrap: namespaces de PID/usuário/IPC/UTS, /proc próprio, ambiente limpo, HOME vazio e temporário, /tmp temporário e executáveis somente leitura. Do host, somente o /work específico deste teste foi montado com escrita. Rede compartilhada com o servidor local. Nenhum perfil pessoal, credencial ou diretório pessoal do host foi montado. |

| **Binário** | **SHA-256 calculado** |
| --- | --- |
| obscura | 547f9d8a60048983f0e45c310f160d1239575af062af28e4f6755e361f8abcbf |
| obscura-worker | 6956274a7e517666386493962866f95a39ace2f71d864ad2e3bac7640145c311 |

Fonte do artefato: release oficial Linux x86_64 (https://github.com/h4ckf0r0day/obscura/releases/latest/download/obscura-x86_64-linux.tar.gz). O redirecionamento observado foi para v0.2.7. Chrome foi extraído do pacote oficial google-chrome-stable_current_amd64.deb, sem instalação global. O chromium previamente disponível era um lançador com destino ausente. A tentativa de instalar o Chromium do Playwright também falhou; o log está anexado.

O Chrome retornou código 134 ao tentar navegar com --headless=new: socket() failed: Operation not permitted (1) em process_singleton_posix.cc. Um teste separado de socket(AF_UNIX) também retornou EPERM. Não foi usado um navegador remoto em substituição à linha de base na mesma máquina.

**2. Parte 1 — páginas locais**

Servidor em http://127.0.0.1:8765. Páginas e JSON completos estão em pages/. A inspeção dos efeitos usa o conteúdo dos elementos de resultado; a presença das mesmas palavras no código JavaScript da página não conta como execução.

| **Verificação** | **Resultado observado** |
| --- | --- |
| Acesso a 127.0.0.1 sem opção | Falhou, código 1; bloqueio explícito de IP privado/interno. |
| Acesso com --allow-private-network | Passou, código 0; h1, parágrafo e link da página estática presentes. |
| Alternativa indicada pelo executável | OBSCURA_ALLOW_PRIVATE_NETWORK=1; indicação registrada na ajuda e no erro. A alternativa por variável não foi executada neste teste. |

| **Efeito na saída --dump html** | **Sem --wait** | **--wait 2** |
| --- | --- | --- |
| Título alterado | 6/6 | 6/6 |
| h1 alterado | 6/6 | 6/6 |
| fetch de JSON / div | 6/6 | 6/6 |
| setTimeout de 500 ms / div | 0/6 | 6/6 |
| <b> do shadow DOM no HTML serializado | 0/6 | 0/6 |

O custom element foi registrado e seu shadow DOM existe: o localizador Playwright test-shadow b retornou shadow-ok. Seu conteúdo não foi serializado no --dump html, em nenhuma das 12 execuções desta parte. Isso distingue ausência na serialização de falha de criação do shadow DOM.

| **Espera** | **Tempos de parede das seis execuções, em segundos** |
| --- | --- |
| Não especificada | 0.167415, 0.164600, 0.169548, 0.165316, 0.164737, 0.164991 |
| 2 | 2.014718, 2.014779, 2.013778, 2.018150, 2.014824, 2.016696 |

**3. Parte 2 — desempenho local**

Uma execução de aquecimento por página, descartada das estatísticas, seguida de dez medidas. Comando Obscura: fetch URL --dump html --allow-private-network, sem espera explícita. O tempo usa perf_counter() antes do lançamento até waitpid bloqueante retornar; inclui inicialização e encerramento do invólucro de isolamento. Saídas foram redirecionadas a arquivos. PSS: soma das leituras Pss: de /proc/PID/smaps_rollup dos processos identificados na árvore a cada amostra, com período alvo de 10 ms. A árvore foi reconstruída a partir de PPID em /proc/PID/stat, incluindo os processos bubblewrap. PSS está em KiB, sem conversão para RSS. O coletor e o servidor HTTP ficam fora da árvore medida.

| **Navegador** | **Página** | **N** | **Parede mediana ms** | **Mín. ms** | **Máx. ms** | **Máximo PSS amostrado: mediana KiB** | **Mín. KiB** | **Máx. KiB** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Obscura | a | 10 | 12.765 | 10.064 | 26.969 | 11119.500 | 156.000 | 16990.000 |
| Obscura | b | 10 | 164.956 | 163.196 | 169.196 | 31493.000 | 31390.000 | 32034.000 |
| Chrome | a | não executado | não executado | não executado | não executado | não executado | não executado | não executado |
| Chrome | b | não executado | não executado | não executado | não executado | não executado | não executado | não executado |

| **Página** | **Amostras/execução** | **Intervalo mediano ms** | **Mín. ms** | **Máx. ms** | **Erros de leitura** | **Execuções sem amostra do Obscura** |
| --- | --- | --- | --- | --- | --- | --- |
| a | 1–3 | 10.075496 | 9.970177 | 10.108289 | 0 | 4 |
| b | 17–17 | 10.000259 | 9.973442 | 10.087394 | 0 | 0 |

**Amostragem curta demais na página (a):** cada execução teve apenas 1–3 amostras; 4/10 execuções não capturaram o processo Obscura em nenhuma amostra. Os valores são máximos amostrados, e não uma medição confiável do pico real do navegador. Quando o processo não é amostrado, o valor pertence somente ao invólucro observado. Na página (b), houve 17–17 amostras por execução, com o Obscura presente em 16–16 delas. Não se afirma que amostras espaçadas em 10 ms capturem picos mais breves. Total de erros de leitura nas séries finais: 0.

Os resultados originais do coletor que dependia de /proc/PID/task/PID/children foram descartados: esse arquivo não é exposto neste ambiente. Uma série intermediária usou wait(timeout=...), cujo retorno por polling foi identificado e substituído por wait() bloqueante. Somente part2-corrected.json e as amostras p2-corrected-* da última execução são usadas nesta tabela. Os registros anteriores foram retidos para auditoria, sem uso nas estatísticas finais.

Na série final de desempenho de (b), o temporizador apareceu em 0/10 saídas. Essa série é distinta das seis repetições da Parte 1, onde o resultado foi 0/6.

Comparação de velocidade ou memória entre Obscura e Chrome: **não executado**, porque o Chrome não chegou a navegar. Nenhuma razão de aceleração ou redução de memória foi calculada.

**4. Parte 3 — Playwright sobre CDP**

Servidor: obscura serve --host 127.0.0.1 --port 9222 --allow-private-network. Conexão por chromium.connect_over_cdp("http://127.0.0.1:9222", timeout=8000). Conexão: passou. Timeout de 8 s por passo; cada passo falho foi repetido uma vez. Os tempos abaixo incluem o preparo local de cada passo, quando previsto no roteiro.

A descoberta CDP /json/version devolveu {"Browser": "Chrome/145.0.0.0", "Protocol-Version": "1.3", "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36", "V8-Version": "14.5.0.0", "WebKit-Version": "537.36", "webSocketDebuggerUrl": "ws://127.0.0.1:9222/devtools/browser"}. Esses metadados anunciam Chrome 145/Linux; a sonda das execuções CLI fetch da Parte 4 anunciou Chrome 143/Windows. São duas superfícies de declaração medidas em modos distintos; não foi determinada a causa da diferença.

| **Passo** | **Obscura 1ª** | **Obscura 2ª** | **Evidência** | **Chrome** |
| --- | --- | --- | --- | --- |
| goto / status | passou | não necessária | HTTP 200 | não executado |
| fill + click no formulário | passou | não necessária | enviado:teste-123 | não executado |
| clique no iframe srcdoc | falhou | falhou | Timeout; 8.010295 s, 8.008256 s | não executado |
| evaluate("1+1") | passou | não necessária | 2 | não executado |
| wait_for_function / timeout-ok | passou | não necessária | timeout-ok | não executado |
| localizador dentro do shadow DOM | passou | não necessária | shadow-ok | não executado |
| screenshot | passou | não necessária | PNG válido, 11211 bytes, 1280×720 | não executado |
| pdf | passou | não necessária | PDF válido, 32012 bytes, 1 página | não executado |
| add_cookies + leitura | passou | não necessária | testcookie=cookie-ok | não executado |
| interceptação / substituição do JSON | passou | não necessária | route-ok | não executado |

O clique no iframe falhou nas duas tentativas. A causa interna não foi determinada. O screenshot foi decodificado pelo Pillow; o PDF foi lido pelo pypdf e contém uma página, sem texto extraível. A validação não inclui equivalência visual com Chrome. Arquivos resultantes: work/playwright.png e work/playwright.pdf. Todos os passos no Chrome: não executado, pelo aborto descrito na seção 1.

**5. Parte 4 — identidade declarada**

**Precisão sobre “sem opções”:** literalmente sem opção, o Obscura bloqueia a URL local antes de enviar a requisição. Captura de cabeçalhos e sonda nesse caso literal: **não executado**, por esse bloqueio. As capturas comparáveis abaixo usam --allow-private-network em ambos os modos; a coluna “padrão” significa sem --stealth, sem override de User-Agent e sem qualquer outra opção de identidade.

| **Cabeçalho HTTP recebido no servidor local** | **Padrão + liberação local** | **--stealth + liberação local** | **Chrome** |
| --- | --- | --- | --- |
| sec-ch-ua | "Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24" | "Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24" | não executado |
| sec-ch-ua-mobile | ?0 | ?0 | não executado |
| sec-ch-ua-platform | "Windows" | "Windows" | não executado |
| upgrade-insecure-requests | 1 | 1 | não executado |
| user-agent | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36 | não executado |
| accept | text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7 | text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7 | não executado |
| sec-fetch-site | none | none | não executado |
| sec-fetch-mode | navigate | navigate | não executado |
| sec-fetch-user | ?1 | ?1 | não executado |
| sec-fetch-dest | document | document | não executado |
| accept-language | en-US,en;q=0.9 | en-US,en;q=0.9 | não executado |
| accept-encoding | gzip,deflate,br | gzip,deflate,br | não executado |
| host | 127.0.0.1:8765 | 127.0.0.1:8765 | não executado |

Ordem, nomes e valores brutos estão em requests.jsonl. Os cabeçalhos de navegação das duas capturas iniciais foram iguais.

| **Sonda — primeira captura de cada modo** | **Padrão + liberação local** | **--stealth + liberação local** | **Chrome** |
| --- | --- | --- | --- |
| navigator.userAgent | "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36" | "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36" | não executado |
| navigator.webdriver | false | false | não executado |
| navigator.userAgentData.brands | [{"brand":"Google Chrome","version":"143"},{"brand":"Chromium","version":"143"},{"brand":"Not A(Brand","version":"24"}] | [{"brand":"Google Chrome","version":"143"},{"brand":"Chromium","version":"143"},{"brand":"Not A(Brand","version":"24"}] | não executado |
| navigator.platform | "Win32" | "Win32" | não executado |
| navigator.languages | ["en-US","en"] | ["en-US","en"] | não executado |
| navigator.plugins.length | 5 | 5 | não executado |
| navigator.hardwareConcurrency | 12 | 6 | não executado |
| navigator.deviceMemory | 4 | 8 | não executado |
| screen | {"width":3840,"height":2160,"availWidth":3840,"availHeight":2120,"colorDepth":24,"pixelDepth":24} | {"width":1366,"height":768,"availWidth":1366,"availHeight":728,"colorDepth":24,"pixelDepth":24} | não executado |
| typeof window.chrome | "object" | "object" | não executado |
| WebGL VENDOR | null | null | não executado |
| WebGL UNMASKED_VENDOR_WEBGL | null | null | não executado |
| WebGL UNMASKED_RENDERER_WEBGL | null | null | não executado |
| fuso horário | "Europe/Berlin" | "Europe/Berlin" | não executado |

getContext("webgl") retornou null nos dois modos; os campos WebGL null não identificam fornecedor. Os valores de CPU, memória, sistema, tela e fuso acima são o que o navegador declarou, e não os recursos reais medidos da máquina.

Foram feitas cinco capturas adicionais por modo, cada uma em um processo novo, para verificar se as diferenças da primeira dupla eram reprodutíveis:

| **Modo** | **Execução** | **CPU declarada** | **deviceMemory** | **screen** | **screen disponível** |
| --- | --- | --- | --- | --- | --- |
| padrão | 1 | 12 | 4 | 3840×2160 | 3840×2120 |
| padrão | 2 | 12 | 2 | 2560×1440 | 2560×1400 |
| padrão | 3 | 4 | 1 | 1440×900 | 1440×860 |
| padrão | 4 | 4 | 0.5 | 1280×720 | 1280×680 |
| padrão | 5 | 2 | 1 | 1536×864 | 1536×824 |
| padrão | 6 | 16 | 1 | 1536×864 | 1536×824 |
| --stealth | 1 | 6 | 8 | 1366×768 | 1366×728 |
| --stealth | 2 | 12 | 4 | 2560×1440 | 2560×1400 |
| --stealth | 3 | 2 | 1 | 1920×1080 | 1920×1040 |
| --stealth | 4 | 6 | 2 | 1366×768 | 1366×728 |
| --stealth | 5 | 2 | 0.5 | 1920×1080 | 1920×1040 |
| --stealth | 6 | 16 | 0.5 | 1280×720 | 1280×680 |

**Fato medido:** sem --stealth, a identidade exposta é de Chrome 143 em Windows e webdriver=false; ela não se apresenta nesses campos como automação. Isso também foi observado na página externa Sannysoft sem a opção de liberação local. Com --stealth, User-Agent, brands, platform, languages, plugins, typeof chrome e fuso permaneceram iguais nas capturas. CPU, memória e tela variaram entre processos nos dois modos. **Inferência limitada:** a diferença da primeira dupla de CPU/tela/memória não pode ser atribuída à flag, pois houve variação também sem ela. Não foi medido um efeito exclusivo e reprodutível de --stealth sobre esses campos nesta amostra. Não se conclui que o navegador seja indetectável.

| **robots.txt local: Disallow: /disallowed/** | **Resultado** |
| --- | --- |
| Sem --obey-robots | GET /disallowed/test ocorreu e retornou robots-reached, código 0. Não houve GET prévio de /robots.txt nessa execução. |
| Com --obey-robots | GET /robots.txt ocorreu; a navegação proibida não ocorreu; código 1 e erro de bloqueio por robots.txt. |
| Padrão observado | Respeito a robots.txt desligado; ativação por --obey-robots. |

**6. Parte 5 — rede por proxy**

Todos os comandos principais desta parte foram obscura fetch URL --dump text --wait 8, com ou sem --stealth. A CA fornecida pelo ambiente foi disponibilizada via SSL_CERT_FILE; a validação TLS permaneceu habilitada. As tentativas iniciais, antes dessa configuração, falharam com invalid peer certificate: UnknownIssuer e não entram nos tempos finais. Sub-recursos acionados normalmente pelas páginas podem aparecer nos logs; nenhuma página de avaliação, outro detector, login ou desafio foi operado. Não houve tentativa de contornar proteção.

**Detectores — resultados retornados**

| **Página** | **Item** | **Padrão** | **--stealth** |
| --- | --- | --- | --- |
| Sannysoft | VIDEO_CODECS | WARN; h264 vazio | WARN; h264 vazio |
| Sannysoft | WebGL Vendor / Renderer | Canvas has no webgl context | Canvas has no webgl context |
| Sannysoft | Broken Image Dimensions | 0x0 | 0x0 |
| Sannysoft | IP / provedor | Não informado na saída capturada | Não informado na saída capturada |
| Incolumitas | fpscanner.WEBDRIVER | FAIL | FAIL |
| Incolumitas | fpscanner.VIDEO_CODECS | WARN | WARN |
| Incolumitas | TCP/IP details.os_mismatch | true | true |
| Incolumitas | TCP/IP relay.flagged | true | true |
| Incolumitas | IP informado pela página | 90.96.176.166 | 90.96.176.166 |
| Incolumitas | ASN / provedor informado | AS13335 Cloudflare, Inc. | AS13335 Cloudflare, Inc. |
| Incolumitas | company informada | Company 6aab14f4TROBNBJI | Company 6aab14f4TROBNBJI |
| Incolumitas | Behavioral Score | ...; nenhum número retornado | ...; nenhum número retornado |

No texto do Sannysoft, VIDEO_CODECS é o alerta explícito; os dois itens WebGL e Broken Image Dimensions acima preservam seus valores sem inventar uma classificação por cor. Os demais itens do Fingerprint Scanner que apareceram em texto estavam ok. No Incolumitas, os cinco New Detection Tests e os seis campos intoli vieram OK; as ocorrências explícitas FAIL/WARN foram as listadas. O IP/ASN é o que a página devolveu, sem validação independente e sem atribuí-lo ao equipamento do usuário. As flags TCP/IP foram observações da página através do proxy.

Captura HTML complementar do Sannysoft, em processos novos, para preservar classes de estado que --dump text remove:

| **Modo** | **Linha observada** | **Classes DOM** |
| --- | --- | --- |
| padrão | WebGL Vendor / Canvas has no webgl context | sem classe / failed |
| padrão | WebGL Renderer / Canvas has no webgl context | sem classe / failed |
| padrão | Broken Image Dimensions / 0x0 | sem classe / failed |
| padrão | VIDEO_CODECS / WARN / { "h264": "" } | sem classe / warn / sem classe |
| --stealth | WebGL Vendor / Canvas has no webgl context | sem classe / failed |
| --stealth | WebGL Renderer / Canvas has no webgl context | sem classe / failed |
| --stealth | Broken Image Dimensions / 0x0 | sem classe / failed |
| --stealth | VIDEO_CODECS / WARN / { "h264": "" } | sem classe / warn / sem classe |

Falhas de JavaScript registradas nos dois modos do Sannysoft: navigator.getUserMedia is not a function e timeout de módulo do beacon. Elas são erros do navegador registrados no stderr, distintos dos rótulos do detector. O Behavioral Score do Incolumitas não foi obtido; não se converte ... em nota nem em aprovação.

**TLS Peet — valores recebidos, com intermediação TLS**

| **Cliente que iniciou a navegação** | **ja3_hash recebido** | **ja4 recebido** | **http_version recebido** |
| --- | --- | --- | --- |
| Obscura padrão | 1155b03e07332133be1676cc48bd70e3 | t13d1517h2_8daaf6152771_cb7bf5808d99 | h2 |
| Obscura --stealth | d6cf5af24a3dc2289c0bd3af37ee754c | t13d1517h2_8daaf6152771_cb7bf5808d99 | h2 |
| Chrome | não executado | não executado | não executado |

**Fato medido:** os dois valores recebidos de JA4 são iguais. **Limite de atribuição:** um diagnóstico de transporte no mesmo endpoint recebeu certificado com emissor O=OpenAI, LLC; CN=openai.com, validado pela CA do ambiente. Portanto o servidor remoto observa a conexão TLS intermediada. Medição do JA4 direto do Obscura, mudança direta causada por --stealth e coincidência com o JA4 direto do Chrome: **não executado**. A linha de base Chrome também não conseguiu iniciar. Não se interpreta a diferença de JA3 recebida como efeito da flag.

**Tempos de fetch externos**

Três execuções por site e modo, sem aquecimento adicional solicitado. Tempo total de parede medido no processo, incluindo inicialização, rede, execução da página e --wait 8; não é latência de rede isolada. Os tempos incluem a configuração de transporte disponível neste ambiente. A espera solicitada é parte da medida. Valores em segundos.

| **URL** | **Modo** | **N sucesso** | **Execuções s** | **Mediana s** | **Mín. s** | **Máx. s** |
| --- | --- | --- | --- | --- | --- | --- |
| https://example.com/ | padrão | 3 | 13.061685, 11.417989, 12.751154 | 12.751 | 11.418 | 13.062 |
| https://example.com/ | --stealth | 3 | 12.738508, 12.610789, 12.668357 | 12.668 | 12.611 | 12.739 |
| https://example.com/ | Chrome | não executado | não executado | não executado | não executado | não executado |
| https://news.ycombinator.com/ | padrão | 3 | 14.232491, 13.797282, 13.682661 | 13.797 | 13.683 | 14.232 |
| https://news.ycombinator.com/ | --stealth | 3 | 13.867765, 13.705292, 13.776504 | 13.777 | 13.705 | 13.868 |
| https://news.ycombinator.com/ | Chrome | não executado | não executado | não executado | não executado | não executado |
| https://moreth.ai/ | padrão | 3 | 19.693423, 17.149802, 17.338229 | 17.338 | 17.150 | 19.693 |
| https://moreth.ai/ | --stealth | 3 | 14.162481, 14.127358, 14.184010 | 14.162 | 14.127 | 14.184 |
| https://moreth.ai/ | Chrome | não executado | não executado | não executado | não executado | não executado |
| https://brainlegal.ai/ | padrão | 3 | 20.821118, 19.792816, 20.134842 | 20.135 | 19.793 | 20.821 |
| https://brainlegal.ai/ | --stealth | 3 | 17.619334, 17.260375, 17.518218 | 17.518 | 17.260 | 17.619 |
| https://brainlegal.ai/ | Chrome | não executado | não executado | não executado | não executado | não executado |

**7. O que não foi executado e por quê**

| **Item** | **Situação / motivo** |
| --- | --- |
| Chrome headless: benchmark local, roteiro Playwright, cabeçalhos, sonda, TLS e tempos externos | não executado — Chrome abortou antes da navegação; criação de socket Unix negada pelo ambiente. A versão foi registrada. |
| Cabeçalhos e sonda em 127.0.0.1 com Obscura literalmente sem opção | não executado — bloqueio de rede privada anterior ao envio. Capturas com --allow-private-network foram realizadas e identificadas separadamente. |
| Alternativa OBSCURA_ALLOW_PRIVATE_NETWORK=1 | não executado — foi verificada a alternativa por flag; a equivalência da variável consta da ajuda, mas não foi testada. |
| TLS direto, JA4 diretamente atribuível aos binários e comparação com Chrome | não executado — tráfego HTTPS passa por proxy que termina TLS; Chrome não navega. |
| Acesso irrestrito direto à internet | não executado — ambiente com rede gerenciada/restrita. O acesso por proxy às URLs autorizadas foi executado. |
| Behavioral Score numérico do Incolumitas | não executado — saída ficou em ...; não houve número a registrar. |
| Registro de quotas via cgroup | não executado — arquivos de limites não expostos. |
| TLS impersonation e tracker blocking como efeitos da flag | não executado — a comparação direta TLS não é possível e não foi feito ensaio específico de bloqueio de trackers. |

A falha repetida no clique do iframe é um teste **executado e falho**, não um item “não executado”. O PSS da página estática foi amostrado, mas sua resolução foi curta demais para informar um pico confiável do processo Obscura.

**8. Ajuda do programa versus observação**

| **Declaração verificável da ajuda** | **Observação própria** | **Divergência** |
| --- | --- | --- |
| --allow-private-network libera loopback; padrão bloqueia | Bloqueio sem flag e acesso com flag observados | Não constatada. |
| --wait explícito é atraso fixo; padrão retorna quando quiescente, com cap de 5 s | --wait 2 capturou o timer em 6/6; padrão retornou antes de 500 ms em 6/6 na Parte 1 | Não demonstra contradição: a ajuda não garante aguardar todo timer pendente. Quiescência interna não foi instrumentada. |
| --stealth: consistent browser fingerprint; TLS e tracker blocking condicionados à feature de build | Identidade de Chrome/Windows já presente sem a flag; CPU/memória/tela variaram entre processos em ambos os modos | Não foi constatada promessa de identidade honesta sem stealth nem de estabilidade entre processos. Não se atribui a variação à flag. |
| --obey-robots respeita robots.txt | Ativação impediu acesso à rota proibida; padrão a acessou | Não constatada. |
| Screenshot requer feature render | PNG válido produzido; PDF válido também produzido por CDP | Não constatada para geração de screenshot. |
| Descrição qualitativa: lightweight headless browser | Tempos e PSS registrados apenas para Obscura | Sem comparação executada, não é uma alegação quantitativa verificável neste teste. |

A ajuda registrada não promete aprovação de todos os detectores nem suporte integral a cada operação Playwright. Assim, o iframe falho e os alertas dos detectores são resultados medidos; não foram convertidos em descumprimento de uma promessa que não consta da ajuda. Não se constatou divergência inequívoca entre as promessas explícitas verificadas da ajuda e o ensaio realizado.

**9. Fatos, inferências e limites**

**Fatos medidos:** versões/hashes; bloqueio/liberação local; contagens e saídas DOM; resultados e repetição Playwright; cabeçalhos e propriedades declaradas; comportamento de robots.txt; tempos brutos; máximos PSS amostrados; mensagens e valores devolvidos pelos detectores e TLS Peet; emissor do certificado do proxy.

**Inferências limitadas:** os campos observados apresentam identidade de navegador comum, sem indicador webdriver=true; variações entre processos impedem atribuir a primeira diferença de hardware à flag; a intermediação TLS impede atribuir ao Obscura o fingerprint recebido no servidor. Não foram estimados resultados ausentes, picos perdidos, desempenho do Chrome, efeito causal de stealth ou nota de detecção.

**Confiança:** alta nas leituras e resultados funcionais registrados; insuficiente no pico real de PSS da página estática. Comparações com Chrome e TLS direto permanecem sem resultado. Outra infraestrutura capaz de iniciar Chrome e fornecer conexão TLS direta permitiria medir as partes ausentes; não altera o que foi observado aqui.

**10. Comandos, scripts e evidências anexos**

O pacote de reprodução contém scripts/, pages/, results/, os dois arquivos de renderização locais e este relatório. Não inclui os binários, que podem ser baixados das mesmas fontes pelos comandos de scripts/setup.sh. Dependências utilizadas: Linux, bubblewrap, curl, dpkg-deb, Python 3, Playwright 1.62.0, Pillow e pypdf. Não é necessário instalar um navegador do Playwright para conectar por CDP ao Obscura.

Sequência de reprodução com o coletor final corrigido:

```bash
bash scripts/setup.sh
# run.py produz os testes e resultados usando os binários em bin/ e chrome/.
# Executar probes adicionais de identidade já faz parte de setup.sh.
# Para obter os arquivos de séries separadas, como nesta sessão:
python3 scripts/remeasure.py
python3 scripts/network.py
python3 scripts/transport.py
python3 scripts/socket_diagnostic.py
python3 scripts/detector_html.py
```

A sequência efetivamente utilizada nesta sessão, após download e ajuda, foi:

```bash
python3 scripts/run.py
python3 scripts/remeasure.py  # correção PPID; série intermediária retida
python3 scripts/remeasure.py  # waitpid bloqueante
python3 scripts/network.py    # repetição após confiar na CA do ambiente
python3 scripts/identity_extra.py
python3 scripts/transport.py
python3 scripts/socket_diagnostic.py
python3 scripts/remeasure.py  # série publicada, sem outras navegações do ensaio
python3 scripts/detector_html.py
python3 scripts/report.py
```

As execuções de medição foram sequenciais dentro de cada série; o servidor local permaneceu no mesmo processo de execução que os navegadores, pois cada comando do ambiente tem seu próprio namespace de rede. A série final de desempenho local ocorreu depois das séries externas, sem outra navegação deste ensaio em paralelo. A carga global da máquina não foi isolada nem quantificada. A série final local está identificada pelos arquivos part2-corrected.json e p2-corrected-*; as séries descartadas permanecem em auditoria. Os arquivos measurements-final.json, part2-corrected.json e network-corrected.json identificam as séries publicadas. measurements.json preserva o ensaio inicial, incluindo falhas de CA e medições descartadas. Os arquivos *.stdout, *.stderr, *.samples.json, requests.jsonl, probes.jsonl, help*.txt e logs permitem auditar as saídas. Os comandos completos de cada execução estão nos JSONs; o invólucro exato é construído por scripts/isolate.py.
