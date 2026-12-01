# Anexo H. Ambiente C (GPT): relatório da segunda rodada, na íntegra

**Obscura 0.2.7 · Segunda rodada de testes**

29 de novembro de 2026. O executável da release Linux x86_64 informou obscura 0.2.7. O SHA-256 de obscura coincide com a referência fornecida. T1 a T4 executados. T5 **não executado**.

**Ambiente e integridade**

| **Item** | **Medição** |
| --- | --- |
| Sistema e arquitetura | Linux 6.18.57 x86_64 |
| vCPUs disponíveis | 9 segundo nproc. A afinidade do processo abrange as CPUs 0 a 8. |
| RAM visível | MemTotal: 10206472 kB em /proc/meminfo |
| Variável TZ herdada | Ausente do ambiente |
| Fuso do sistema | /etc/localtime aponta para /usr/share/zoneinfo/America/Sao_Paulo. O comando date informou −03, deslocamento −0300. |
| HTTPS na rota padrão para example.com | curl registrou proxy em 127.0.0.1, CONNECT 200, proxy_used=1 e verificação do certificado com código 0. |
| Certificado recebido | Titular CN=example.com. Emissor C=US, ST=California, L=San Francisco, O=OpenAI, LLC, CN=openai.com. O proxy termina TLS na rota testada. |
| Chrome disponível | Google Chrome 158.0.8127.88 respondeu a --version. O teste local com --headless=new --dump-dom terminou com código 134, stdout vazio e socket() failed: Operation not permitted (1). |

| **Arquivo** | **SHA-256** |
| --- | --- |
| obscura | 547f9d8a60048983f0e45c310f160d1239575af062af28e4f6755e361f8abcbf |
| obscura-worker | 6956274a7e517666386493962866f95a39ace2f71d864ad2e3bac7640145c311 |
| obscura-x86_64-linux.tar.gz | 11b53d27cd743e00e196e216920e7f3f794cf378e3f1792b8d25d3beabaf9cad |

Origem do pacote: <https://github.com/h4ckf0r0day/obscura/releases/latest/download/obscura-x86_64-linux.tar.gz>. Download HTTP 200, 72.018.118 bytes.

**T1 · Pedidos ao proxy de rastreadores**

| **Domínio** | **Sem ****--stealth** | **Com ****--stealth** |
| --- | --- | --- |
| www.google-analytics.com | 3/3 | 0/3 |
| www.googletagmanager.com | 3/3 | 0/3 |
| connect.facebook.net | 3/3 | 3/3 |
| static.doubleclick.net | 3/3 | 0/3 |
| example.com | 3/3 | 3/3 |
| cdn.jsdelivr.net | 3/3 | 3/3 |

Cada célula conta execuções em que o proxy recebeu pelo menos um CONNECT domínio:443. Cada processo abriu a mesma página local por file://, com seis scripts HTTPS no caminho /probe.js e espera explícita de três segundos. Cada execução teve proxy próprio, que registrou somente a primeira linha e respondeu 502. O HTML foi carregado nas seis execuções válidas.

Na tentativa preliminar com a página em HTTP de loopback, o proxy recebeu o GET da própria página e devolveu 502 nas seis tentativas. O servidor de origem não recebeu esses pedidos. Os registros preliminares estão separados e foram excluídos da contagem.

**T2 · Distribuição do fingerprint**

| **Propriedade** | **Sem ****--stealth**** · valor (contagem)** | **Com ****--stealth**** · valor (contagem)** | **Conjuntos iguais?** |
| --- | --- | --- | --- |
| navigator.hardwareConcurrency | 2 (6), 4 (7), 6 (4), 8 (4), 12 (2), 16 (7) | 2 (3), 4 (6), 6 (2), 8 (5), 12 (4), 16 (10) | Sim |
| navigator.deviceMemory | 0.25 (7), 0.5 (7), 1 (3), 2 (3), 4 (6), 8 (4) | 0.25 (5), 0.5 (5), 1 (8), 2 (7), 4 (3), 8 (2) | Sim |
| screen.width (px) | 1280 (2), 1366 (4), 1440 (7), 1536 (4), 1680 (3), 1920 (3), 2560 (4), 3840 (3) | 1280 (3), 1366 (6), 1440 (3), 1536 (4), 1680 (5), 1920 (1), 2560 (2), 3840 (6) | Sim |

Trinta processos novos por modo, alternados, com 60 PIDs distintos. Cada processo abriu uma página HTTP local e devolveu as três propriedades na mesma avaliação JavaScript. Cada célula de frequências soma 30.

**T3 · Fuso horário**

| **TZ do processo** | **Fuso informado por Intl** |
| --- | --- |
| Removida | Europe/Berlin |
| Asia/Tokyo | Asia/Tokyo |
| America/Sao_Paulo | America/Sao_Paulo |

Um processo novo por condição, todos sem --stealth. A leitura foi Intl.DateTimeFormat().resolvedOptions().timeZone.

**T4 · Identidade em modo servidor**

| **Campo ou ponto de observação** | **Sem ****--stealth** | **Com ****--stealth** |
| --- | --- | --- |
| /json/version → Browser | Chrome/145.0.0.0 | Chrome/145.0.0.0 |
| /json/version → User-Agent | Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36 | Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36 |
| navigator.userAgent | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36 |
| navigator.platform | Win32 | Win32 |
| User-Agent recebido no GET local | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36 | Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36 |

Uma instância nova de obscura serve por modo. O endpoint de descoberta e a conexão CDP eram locais. A leitura JavaScript e o cabeçalho HTTP correspondem à mesma navegação, identificada pelo caminho da página.

**T5 · Tempo e TLS em rede direta**

| **Medição solicitada** | **Estado** | **Motivo** |
| --- | --- | --- |
| Cinco rodadas intercaladas dos três comandos em example.com, news.ycombinator.com, moreth.ai, brainlegal.ai e na página da LGPD na Wikipédia | **não executado** | A rota HTTPS medida termina TLS no proxy. O Chrome também falhou no teste headless local. |
| Tempo de parede, bytes por saída e trechos de 300 caracteres quando a diferença ultrapassasse 20% | **não executado** | Nenhum comparativo de T5 foi iniciado. |
| ja4 e http_version dos três clientes em tls.peet.ws/api/clean | **não executado** | Mesmas precondições. O endpoint não foi consultado. |

**Fato medido e inferência**

**Fatos.** Em T1, os quatro domínios de rastreamento produziram CONNECT em todas as execuções sem stealth. Com stealth, apenas connect.facebook.net, entre os quatro, chegou ao proxy. Os dois controles chegaram em todas as execuções. Em T2, os três conjuntos de valores observados coincidiram entre os modos, com contagens diferentes. Em T3, os dois fusos definidos explicitamente coincidiram com a resposta do JavaScript. Com TZ removida, o processo informou Europe/Berlin. Em T4, as duas instâncias anunciaram Linux e Chrome 145 no endpoint de descoberta, enquanto a página e o servidor HTTP registraram Windows e Chrome 143.

**Inferência limitada.** O padrão de T1 é compatível com bloqueio anterior ao CONNECT para três URLs com stealth. A medição termina no proxy e não identifica a regra interna. As frequências de T2 descrevem estes 60 processos. A observação única com TZ removida não estabelece um fuso padrão fixo.

**Scripts e dados**

O ZIP contém local_tests.py, a página t1.html, environment.sh, system_zone.sh, acquire.sh e summarize.py. A pasta raw contém argumentos, stdout, stderr, PIDs dos processos fetch, primeiras linhas do proxy, registros de origem, respostas de descoberta e de JavaScript, certificado recebido e diagnóstico do Chrome. Os arquivos pilot-t1-http-* documentam a tentativa preliminar.

Para reproduzir os testes locais em uma cópia extraída, a partir da pasta dos scripts, use Python 3 com o pacote websockets (versão usada: 16.0). Aponte OBSCURA para o binário. O teste de ambiente também requer CHROME e ARCHIVE definidos como caminhos absolutos.

```bash
bash acquire.sh "$PWD/bin"
export OBSCURA="$PWD/bin/obscura"
export ARCHIVE="$PWD/bin/obscura-r2.tar.gz"
# Defina CHROME com o caminho absoluto do executável disponível.
bash environment.sh raw
bash system_zone.sh > raw/system-zone.txt
python3 local_tests.py T1-http T1 T2 T3 T4
```

**Não executado nesta rodada:** somente as medições externas de T5, pelos motivos da tabela. A confiança é alta para as contagens registradas. Novas amostras podem alterar as frequências e ampliar os conjuntos observados.
