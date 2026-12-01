# Anexo A. Protocolos de teste

Os protocolos A.1 e A.2 foram entregues ao Grok e ao GPT em conversas novas, segundo o registro do autor (as conversas não estão anexadas). O protocolo A.1 saiu de um ensaio exploratório prévio no ambiente A (Claude). O protocolo A.2 foi formulado depois da leitura dos relatórios da primeira rodada dos três ambientes. O ambiente A executou versões desses testes com diferenças de desenho, listadas no Anexo I, e replicou ao menos um achado já relatado por outro ambiente. Os protocolos identificam a versão, o hash de referência e os marcadores das páginas de teste. Não fornecem como gabarito as medições de desempenho nem os resultados das sondas.

**A.1 Protocolo da primeira rodada**

Você vai executar um teste técnico independente de um navegador headless de código aberto e relatar apenas o que medir. Não pesquise avaliações de terceiros, não reproduza números do README e não estime nada: se um passo não puder ser executado, escreva "não executado" e o motivo.

OBJETO

Obscura, release oficial para Linux x86_64:

https://github.com/h4ckf0r0day/obscura/releases/latest/download/obscura-x86_64-linux.tar.gz

Registre a versão (obscura --version) e o sha256 dos dois binários. Referência esperada para a versão 0.2.7:

obscura: 547f9d8a60048983f0e45c310f160d1239575af062af28e4f6755e361f8abcbf

Se a versão ou o hash forem diferentes, prossiga, mas avise no início do relatório.

Linha de base: Google Chrome ou Chromium headless (--headless=new) na mesma máquina. Registre a versão.

AMBIENTE

Linux x86_64 com execução de código. Informe vCPUs, RAM, e se há acesso aberto à internet. Rode o binário em diretório isolado, sem credenciais ou dados pessoais no ambiente.

LIMITES ÉTICOS (obrigatórios)

Teste somente páginas locais criadas por você, as páginas públicas listadas abaixo e nada mais. Não tente contornar Cloudflare, DataDome, CAPTCHA ou qualquer proteção de sites de terceiros. Não faça login em nada.

PARTE 1: PÁGINAS LOCAIS

Sirva por HTTP em 127.0.0.1 três páginas:

a) estática: um h1, um parágrafo e um link.

b) com JavaScript, que: altera o título e o texto de um h1; busca um JSON local por fetch e escreve o valor em uma div; escreve "timeout-ok" em outra div após setTimeout de 500 ms; registra um custom element com shadow DOM aberto contendo <b>shadow-ok</b>.

c) formulário com input e botão submit (o handler escreve "enviado:" + valor em uma div) e um iframe via srcdoc com um botão cujo clique escreve "iframe-click-ok" em uma div da página pai.

Verifique e relate:

1. Se o Obscura acessa 127.0.0.1 sem nenhuma opção, e o que é necessário para liberar.

2. Se cada efeito da página (b) aparece no resultado de "obscura fetch" sem opção de espera. Repita 6 vezes e informe em quantas o texto do setTimeout apareceu. Repita com --wait 2.

PARTE 2: DESEMPENHO

Para as páginas (a) e (b), compare "obscura fetch URL --dump html" com "chrome --headless=new --dump-dom URL". Faça 1 execução de aquecimento e 10 medidas de cada. Meça tempo total de parede e pico de memória somando o PSS de toda a árvore de processos (leitura de /proc/PID/smaps_rollup a cada 10 ms). Informe mediana, mínimo e máximo. Diga se a amostragem foi curta demais para algum caso.

PARTE 3: COMPATIBILIDADE COM PLAYWRIGHT

Inicie "obscura serve" e conecte o Playwright por connect_over_cdp. Rode o mesmo roteiro no Obscura e no Chrome, com timeout de 8 s por passo, e marque passou ou falhou em cada um:

goto (status), fill + click no formulário, clique no botão dentro do iframe, evaluate("1+1"), wait_for_function aguardando "timeout-ok", localizador dentro do shadow DOM, screenshot, pdf, add_cookies + leitura, interceptação de rota substituindo o JSON.

Repita uma segunda vez qualquer passo que falhar. Informe a versão do Playwright.

PARTE 4: IDENTIDADE DECLARADA

Com um servidor local que registre cabeçalhos, capture os cabeçalhos HTTP enviados por: Obscura sem opções, Obscura com --stealth, Chrome headless.

Com uma página local de sonda, registre nos três casos: navigator.userAgent, webdriver, userAgentData.brands, platform, languages, plugins.length, hardwareConcurrency, deviceMemory, screen, typeof window.chrome, fornecedor WebGL, fuso horário.

Responda objetivamente: sem nenhuma opção, o Obscura se identifica como automação ou como navegador comum? O que muda com --stealth? Existe opção para respeitar robots.txt e ela vem ligada ou desligada por padrão?

PARTE 5: REDE ABERTA (somente se houver internet)

Com e sem --stealth, usando "fetch URL --dump text --wait 8":

https://bot.sannysoft.com/

https://bot.incolumitas.com/

https://tls.peet.ws/api/clean

Relate cada item reprovado ou em alerta nos dois detectores e o IP ou provedor que eles identificaram. No tls.peet.ws, registre ja3_hash, ja4 e http_version do Obscura sem opções, do Obscura com --stealth e também do Chrome headless (linha de base). Diga se o JA4 do Obscura muda com --stealth e se coincide com o do Chrome.

Meça ainda o tempo de fetch (3 execuções, com e sem --stealth, Obscura e Chrome) em: https://example.com/ , https://news.ycombinator.com/ , https://moreth.ai/ , https://brainlegal.ai/

RELATÓRIO

1. Ambiente, versões e hashes.

2. Uma tabela por parte, com os valores medidos.

3. Lista do que não foi executado e por quê.

4. Divergências entre o que o projeto promete na ajuda do programa e o que você observou.

5. Separe explicitamente fato medido de inferência.

6. Anexe os comandos e scripts usados, para que o teste possa ser repetido.

Não inclua recomendação de uso nem conclusão jurídica.

Defeito conhecido deste protocolo: a Parte 5 associa a opção --wait 8 às consultas aos detectores e, em seguida, pede tempos em quatro sites, sem dizer se a espera se aplica a eles. Os ambientes B e C aplicaram a espera fixa de oito segundos aos comandos do Obscura; esses tempos descrevem o comando com espera e não servem para comparação de desempenho. No ambiente A, segundo o autor, os tempos da primeira rodada foram medidos sem a espera, mas sem navegador de comparação. Por essas razões, o quadro de tempos em sites externos do artigo usa apenas a segunda rodada.

**A.2 Protocolo da segunda rodada**

Teste técnico independente, segunda rodada. Relate apenas o que medir. Não pesquise avaliações, não estime: o que não puder executar, marque "não executado" com o motivo. Separe fato medido de inferência.

OBJETO

Obscura 0.2.7, release oficial Linux x86_64:

https://github.com/h4ckf0r0day/obscura/releases/latest/download/obscura-x86_64-linux.tar.gz

sha256 esperado do binário obscura: 547f9d8a60048983f0e45c310f160d1239575af062af28e4f6755e361f8abcbf

Informe versão, hash, vCPUs, RAM, valor da variável TZ do ambiente e se o HTTPS sai direto ou por proxy que termina TLS (verifique o emissor do certificado recebido).

LIMITES

Somente páginas locais e as URLs listadas. Não contorne proteções de terceiros. Sem login.

T1. BLOQUEIO DE RASTREADORES

Página local com seis <script src> externos: www.google-analytics.com, www.googletagmanager.com, connect.facebook.net, static.doubleclick.net, e dois controles (example.com e cdn.jsdelivr.net). Suba um proxy HTTP local que apenas registre a primeira linha de cada pedido (CONNECT host) e responda 502. Rode "obscura --allow-private-network --proxy http://127.0.0.1:PORTA fetch URL --wait 3", 3 vezes sem --stealth e 3 vezes com --stealth, com proxies ou logs separados. Tabela: para cada domínio, em quantas execuções foi pedido em cada modo.

T2. DISTRIBUIÇÃO DO FINGERPRINT

30 processos novos sem --stealth e 30 com --stealth, registrando navigator.hardwareConcurrency, navigator.deviceMemory e screen.width. Informe, por modo, o conjunto de valores distintos e a contagem de cada um. Diga se os conjuntos diferem entre os modos.

T3. FUSO HORÁRIO

Registre Intl.DateTimeFormat().resolvedOptions().timeZone em três condições: variável TZ removida, TZ=Asia/Tokyo, TZ=America/Sao_Paulo.

T4. IDENTIDADE NO MODO SERVIDOR

Com "obscura serve", sem e com --stealth, registre: campos Browser e User-Agent de /json/version; navigator.userAgent e navigator.platform dentro de uma página; cabeçalho User-Agent recebido por um servidor local.

T5. TEMPO E TLS EM REDE DIRETA

Execute somente se um Chrome ou Chromium headless funcionar na mesma máquina e o HTTPS não passar por proxy que termina TLS. Caso contrário, marque não executado.

URLs: https://example.com/ , https://news.ycombinator.com/ , https://moreth.ai/ , https://brainlegal.ai/ , https://pt.wikipedia.org/wiki/Lei_Geral_de_Prote%C3%A7%C3%A3o_de_Dados_Pessoais

Para cada URL, 5 execuções intercaladas de: "obscura fetch URL --dump html" (sem --wait), o mesmo com --stealth, e "chrome --headless=new --dump-dom URL". Registre tempo de parede e o tamanho em bytes da saída de cada navegador. Se os tamanhos diferirem mais de 20%, transcreva os primeiros 300 caracteres de cada saída.

Em https://tls.peet.ws/api/clean registre ja4 e http_version dos três.

RELATÓRIO

Ambiente e hashes; uma tabela por teste; lista do não executado; fato versus inferência; scripts usados. Sem recomendação de uso e sem conclusão jurídica.

**A.3 Instrução complementar ao Grok na segunda rodada**

Na primeira versão do relatório da segunda rodada, o Grok deixou de executar o T5 por interpretar o certificado público de example.com como sinal de proxy. Recebeu então a instrução abaixo e executou o teste. Segundo o autor, os testes T1 a T4 permaneceram iguais após a instrução; somente a versão final está reproduzida (Anexo F). Ressalva: a instrução afirma que valores diferentes de JA4 indicam conexão direta. O critério é compatível com conexão direta nas rotas examinadas, mas não estabelece a topologia de todas as conexões do ambiente.

O certificado que você recebeu de example.com (Cloudflare TLS Issuing ECC CA 3) é o certificado público do próprio site, não um proxy do seu ambiente. Para confirmar, consulte https://tls.peet.ws/api/clean com curl e com o Chromium e compare os valores de ja4: se forem diferentes entre si, a conexão é direta. Sendo direta, execute o T5 completo conforme o enunciado original.

**A.4 Protocolo complementar (terceira rodada)**

Executado até agora apenas no ambiente A; os resultados estão no fim do Anexo C. O texto abaixo é o protocolo proposto para réplica.

Teste técnico independente. Relate apenas o que medir; o que não puder executar, marque "não executado" com o motivo.

OBJETO: Obscura 0.2.7, pacote oficial padrão para Linux x86_64 (obscura-x86_64-linux.tar.gz da tag v0.2.7). Informe versão e sha256 do executável. Esperado: 547f9d8a60048983f0e45c310f160d1239575af062af28e4f6755e361f8abcbf

PREPARO: servidor HTTP local em 127.0.0.1 que registre, para cada pedido, o caminho e os cabeçalhos User-Agent, sec-ch-ua e sec-ch-ua-platform. Ele deve servir: /robots.txt com "User-agent: *" e "Disallow: /disallowed/"; uma página em /disallowed/ e outra em /allowed/; e uma página de sonda que exponha navigator.userAgent, navigator.appVersion, navigator.platform, navigator.userAgentData.brands e navigator.userAgentData.platform. Use --allow-private-network em todas as execuções.

T6. Execute a sonda sem a opção --user-agent e com --user-agent "TesteBot/1.0", nos modos fetch e serve (neste, navegando por Playwright via connect_over_cdp), 3 vezes cada. Tabela: valor de cada campo (cabeçalhos e JavaScript) sem e com a opção.

T7. Para cada modo (fetch, scrape, serve via Playwright e, se conseguir, mcp), tente acessar a página em /disallowed/ sem e com --obey-robots, 3 vezes cada. Tabela: em cada caso, se o servidor recebeu pedido de /robots.txt e se recebeu pedido da página proibida.

RELATÓRIO: ambiente e hash; as duas tabelas; não executado; fato versus inferência; roteiros usados. Sem recomendação de uso e sem conclusão jurídica.
