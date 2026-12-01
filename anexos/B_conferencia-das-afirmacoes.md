# Anexo B. Conferência das afirmações do artigo contra os dados

Consolidação feita pelo autor do ensaio do ambiente A. Cada linha indica onde, nos anexos ou na documentação do projeto, está a base da afirmação. R1, R2 e R3 são as rodadas. "Errata de C" é a errata que abre o Anexo C. Nas leituras de /proc, o rótulo "kB" corresponde a KiB (1.024 bytes).

**B.1 Afirmações numéricas e factuais do artigo**

| **#** | **Afirmação no artigo** | **Valor de origem** | **Onde** | **Observação** |
| --- | --- | --- | --- | --- |
| 1 | Mesmo hash SHA-256 do executável | 547f9d8a...8abcbf | C (cabeçalho), E § 1, F, G § 1, H | Prova igualdade de conteúdo do executável, não autoria. H traz também o hash do pacote compactado. |
| 2 | Versão 0.2.7; testes em 29/11/2026 | obscura 0.2.7 | C, E, F, G, H | F não imprime data própria. |
| 3 | Pacote padrão, sem transporte furtivo; variante "-stealth" em separado | tabela de arquivos do README da versão: sem sufixo, "Stealth transport: No"; "-stealth", "Yes" | README da tag v0.2.7; guia de configuração ("Use a -stealth archive") | Documentação do projeto. A variante não foi testada. |
| 4 | Declaração Chrome 143 em Windows sem modo furtivo e sem alterar o identificador (cabeçalhos) | User-Agent Chrome/143 em Windows e sec-ch-ua-platform "Windows" em A, B e C; marca e versão no cabeçalho sec-ch-ua em A e C | Errata de C (cabeçalhos transcritos), E parte 4, G § 5 | Sondas locais, com o acesso local liberado. Em B, marcas e versões aparecem na leitura por JavaScript. |
| 5 | Plataforma Win32 lida pelo JavaScript | navigator.platform "Win32" | Errata de C, E parte 4, G § 5 |  |
| 6 | Página externa leu o mesmo identificador | UA Chrome/143 Windows no texto de bot.sannysoft.com | Errata de C (transcrição; original apagado), G § 5 | Só A e C, com força documental diferente. G não discrimina "Win32" no acesso externo. |
| 7 | Navegadores de comparação declararam HeadlessChrome em Linux | UA "X11; Linux x86_64 ... HeadlessChrome/153" | Errata de C, E parte 4 | A: Chrome for Testing 153.0.8010.12. B: Chromium 153.0.8010.52. |
| 8 | Guia do projeto: perfil padrão com identidade de Chrome em Windows; sem renderizador WebGL; fuso padrão Europe/Berlin | "The default profile uses a Windows Chrome identity"; "canvas.getContext('webgl') returns null"; "Default is Europe/Berlin" | docs/Configure-stealth-and-proxies.md, tag v0.2.7 | Documentação do projeto, lida no código-fonte da tag (commit 0ecc4177). |
| 9 | Memória do Obscura, comando único | A: 31,0 e 31,1 MiB (duas séries). B: cerca de 31.300 KiB = 30,6 MiB. C: 31.493 KiB = 30,8 MiB | Errata de C (séries), E parte 2, G § 3 | Medianas dos máximos amostrados. As dez observações de cada série não estão anexadas. |
| 10 | Memória do navegador de comparação | A: 295,4 e 297,8 MiB. B: cerca de 388.000 KiB = 378,9 MiB (extremos 384.150 e 391.028 KiB) | Errata de C, E parte 2 |  |
| 11 | "Aproximadamente 9,5 e 12,4 vezes" | A: 295,4/31,0 = 9,53 e 297,8/31,1 = 9,58. B: 388.000/31.300 = 12,40 | conta do autor | O valor de B usa medianas aproximadas do relatório. |
| 12 | Projeto anuncia 30 MB; sua suíte mede pico de RSS de processos iniciados por página | README: "30 MB"; suíte: "peak memory (GNU time -v maximum resident set size), median over N validated runs"; "cold process per page" | README da tag; compare/README.md do repositório obscura-benchmark | Métrica diferente da soma de PSS amostrada usada aqui. |
| 13 | Modo servidor: cerca de 64 MiB | Pss 65.199 KiB = 63,7 MiB | Errata de C | Leitura única, ambiente A. |
| 14 | Tempo, página local com JavaScript | Obscura: A 178 e 177 ms; B 173 ms; C 164,956 ms. Comparação: A 415 e 401 ms; B 1.134 ms | Errata de C, E parte 2, G § 3 | Medianas de 10. Em B, o máximo do Obscura foi 522 ms. |
| 15 | Tempo no example.com | A: Obscura 53, 54, 48, 56, 48 ms; Chrome 610, 593, 614, 600, 643 ms. B: Obscura 0,045, 0,040, 0,049, 0,047, 0,045 s; Chromium 0,986, 0,989, 1,005, 0,943, 1,063 s | C R2, F T5 | Saídas de 2.375 bytes nos dois navegadores. |
| 16 | Tempo no moreth.ai | A: Obscura 1277, 1334, 1437, 1493, 1259 ms; Chrome 1216, 1143, 1639, 1202, 1136 ms. B: Obscura 0,600, 0,496, 0,487, 0,511, 0,501 s; Chromium 1,551, 1,407, 1,678, 1,621, 1,612 s | C R2, F T5 | Ordem original. |
| 17 | Tempo no brainlegal.ai | A: Obscura 2287, 2473, 2656, 2290, 2297 ms; Chrome 1638, 1604, 1506, 1520, 1665 ms. B: Obscura 0,650, 0,578, 0,578, 0,565, 0,584 s; Chromium 1,966, 1,756, 1,900, 1,872, 1,768 s | C R2, F T5 |  |
| 18 | "11% a mais", "43% a mais", "cerca de um terço" | 1,334/1,202 = 1,110; 2,297/1,604 = 1,432; 0,501/1,612 = 0,311; 0,578/1,872 = 0,309 | conta do autor | Razões entre medianas. |
| 19 | Chrome antes em quatro de cinco ciclos (A, moreth.ai); sem sobreposição no brainlegal.ai | diferenças por ciclo: +61, +191, -202, +291, +123 ms; menor tempo do Obscura (2.287) acima do maior do Chrome (1.665) | conta do autor sobre 16 e 17 |  |
| 20 | Critérios de conclusão diferentes | Obscura: "returns once the page is quiescent" (até 5 s); Chrome com --dump-dom entrega o DOM serializado | Anexo D (trecho da ajuda, opção --wait); C R2, ressalva 2 | O instante exato da devolução do Chrome não foi isolado. |
| 21 | Hacker News: saída muito menor na comparação; Wikipédia: página de erro | Hacker News: 1.632 bytes em A (conteúdo não inspecionado) e em um ciclo de B. Wikipédia: página de erro da Wikimedia em um ciclo de B | C R2, F T5 | Não se determinou se a saída curta era resposta parcial, diferente ou de erro. |
| 22 | Tamanho das saídas nos dois sites do quadro | moreth.ai: A 68.190 / 68.095; B 68.190 / 67.990 (um ciclo com 67.668). brainlegal.ai: A 65.203 / 65.203; B 65.203 / 64.528 | C R2, F T5 | Em A, medido em execução separada (Anexo D, rw.sh). |
| 23 | Playwright: 9 de 10; clique no iframe falhou na repetição | 9/10 no Obscura em A, B, C; 10/10 na comparação em A e B | C R1, E parte 3, G § 4 | Em A: Obscura por CDP, Chrome lançado pelo Playwright (Anexo D, pw.py). Versões 1.63.0, 1.65.1 e 1.62.0. |
| 24 | Conteúdo com atraso, sem espera | A 2/6; B 4/6; C 0/6 e 0/10 | C R1, E parte 1, G §§ 2 e 3 |  |
| 25 | Com espera de dois segundos | B 6/6; C 6/6; A: captura em uma tentativa | E parte 1, G § 2; C R1 ("capturou") e errata de C | Em A, o número de tentativas vem do registro do autor; o relatório da rodada não o informa e o comando não está em roteiro. |
| 26 | Chrome também não capturou sem espera | A: 0/3 | C R1 | Só A. |
| 27 | Tentativas de conexão a rastreadores | GA, GTM, DoubleClick: 3/3 sem a opção e 0/3 com ela, em cada ambiente. Facebook e controles: 3/3 nos dois modos | C R2, F T1, H T1 | Proxy respondia 502. Caminhos dos recursos e forma de abrir a página variaram (H usou file://). |
| 28 | 160 processos; faixas sobrepostas; diferenças pontuais | A 20+20, B 30+30, C 30+30. B: largura 1536 só com a opção. A: 16 núcleos e 0,5 de memória só sem a opção | C R2, F T2, H T2 | Em A, nenhuma largura de tela foi tabulada. |
| 29 | Cabeçalhos de navegação iguais nos dois modos | comparação das capturas | Errata de C, E parte 4, G § 5 |  |
| 30 | JA4 e HTTP iguais nos dois modos, diferentes da comparação | Obscura: t13d1011h1_61a7ad8aa9b6_3fcd1a44f3e3, HTTP/1.1. Chrome (A): t13d1518h2_8daaf6152771_4980c97edce0, h2. Chromium (B): t13d1517h2_8daaf6152771_cb7bf5808d99, h2 | C R1 e R2, E parte 5, F T5 | Valores devolvidos pelo serviço tls.peet.ws. C não atribuível (G § 6). |
| 31 | JA3 variou entre conexões | A: quatro valores (errata de C). B: 08a8b18b..., b90807e8... | Errata de C, E parte 5 |  |
| 32 | B registrou indícios de conexão sem intermediário; A não | B: JA4 distintos para curl e Chromium no mesmo destino | F (ambiente); errata de C | Indício, não prova da rota de cada cliente. |
| 33 | Opção de robots.txt: desligada por padrão; referência de linha de comando e ajuda a limitam a fetch e scrape; README a lista na tabela do modo servidor | "--obey-robots applies to fetch and scrape"; README, seção "obscura serve": "--obey-robots, off, Respect robots.txt" | docs/CLI-reference.md e README da tag; Anexo D (ajuda) | As duas fontes do projeto divergem. No ambiente A, o teste em serve acompanhou a referência de linha de comando. |
| 34 | Com a opção, no modo fetch, o programa consulta o arquivo e não acessa o caminho proibido | pedido de /robots.txt; sem pedido da página | G § 5; C R3 (T7) | C e A. |
| 35 | No modo servidor, a opção não teve efeito (4 de 4) | sem pedido de /robots.txt; página proibida acessada | C R3 (T7) | Só A, sem réplica. |
| 36 | Trocar o identificador: UA e JavaScript mudam; client hints seguem declarando Google Chrome 145; plataforma diverge | sec-ch-ua "Google Chrome";v="145"; sec-ch-ua-platform "Linux"; navigator.platform "Win32"; userAgentData.platform "Windows" | C R3 (T6); expressão de leitura no Anexo D | Só A, sem réplica. Oito execuções ao todo, três delas só de cabeçalhos. |
| 37 | Guia: a opção substitui o User-Agent e não altera o sistema do hospedeiro nem o perfil TLS | "--user-agent overrides the User-Agent; it does not change the host operating system or TLS profile" | docs/Configure-stealth-and-proxies.md |  |
| 38 | Fuso de Berlim sem a variável TZ | Europe/Berlin | C R2, F T3, H T3 | B e C testaram também Tóquio e São Paulo; A testou Tóquio. |
| 39 | WebGL nulo no Obscura | sem contexto em A, B, C | Errata de C, E parte 4, G § 5 | O Chromium de B tinha contexto; o Chrome de A, com --disable-gpu, não (errata de C). |
| 40 | Endpoint de descoberta anunciou Chrome 145 em Linux | /json/version: Browser "Chrome/145.0.0.0"; User-Agent com "X11; Linux x86_64" | C R2, F T4, G § 4, H T4 | B não conseguiu a leitura por JavaScript no modo servidor. O mesmo endpoint não foi consultado nos navegadores de comparação. |
| 41 | Máquinas | A: 2 vCPU, 8.023 MiB (local); host compartilhado de 32 vCPU para sites reais. B: 2 vCPU, 1,9 GiB. C: 9 vCPU, 9,733650 GiB | Errata de C, C R2, E, G § 1 |  |
| 42 | Rust; Apache 2.0; "stealthy" | README e arquivo LICENSE da tag v0.2.7 | documentação do projeto |  |
| 43 | Primeiro registro do repositório em 13/04/2026 | primeiro commit (2e5d63cc), "Initial commit" | histórico do repositório |  |
| 44 | Cerca de 37 mil estrelas | 36,9 mil na consulta do autor à página do repositório em 29/11/2026 | registro do autor | Não há cópia datada da contagem. |

**B.2 Afirmações de método e de descrição**

| **#** | **Afirmação no artigo** | **Base** | **Observação** |
| --- | --- | --- | --- |
| M1 | Protocolo 1 saiu do ensaio de A; protocolo 2 foi redigido após os relatórios da primeira rodada | Anexo A, abertura; C R2 | Registro do autor. |
| M2 | B e C em conversas novas, sem resultados alheios | registro do autor | As conversas não estão anexadas. |
| M3 | A conheceu os relatórios de B e C entre as rodadas | C R2 ("Réplica do achado do GPT"), quanto a um achado; no mais, registro do autor |  |
| M4 | Execuções não idênticas | Anexo I, tabela de diferenças |  |
| M5 | Alvos acessados | Anexos A.1 e A.2; C R1 e R2; E; F; G; H | C não acessou a Wikipédia. A tentou também uma página de teste que retornou 502. |
| M6 | C não fez o Chrome navegar nem mediu a conexão sem intermediário | G §§ 1 e 6; H | O Chrome de C informou a versão e abortou ao navegar. |
| M7 | Nenhum protocolo previa contornar proteção; relatórios não registram tentativa | Anexos A.1, A.2, A.4; relatórios | Não há trilha integral das sessões. |
| M8 | O que os anexos não incluem | nota de abertura dos anexos; errata de C; Anexo D; E § 6; F; G § 10; H |  |
| M9 | Cinco ciclos por site, sem controle de cache ou rota | C R2 (rw.sh no Anexo D), F T5 | Cada ciclo intercalou três comandos; o quadro apresenta dois. |
| M10 | Testes complementares só em A | C R3; Anexo A.4 |  |

**B.3 Fontes normativas e técnicas**

| **#** | **Afirmação** | **Fonte** | **Conferência** |
| --- | --- | --- | --- |
| N1 | LGPD: art. 4º, I e II (a alínea b do inciso II mantém aplicáveis os arts. 7º e 11 ao tratamento para fins exclusivamente acadêmicos); art. 6º, VI e X; art. 7º, §§ 3º, 4º, 6º e 7º; art. 9º, III e IV; art. 37 | texto compilado da Lei 13.709/2018 no portal do Planalto | conferido em 29/11/2026 |
| N2 | RFC 9309: seção 1 (coletores automatizados; regras não são autorização de acesso); seção 2.2.1 (identificação com o nome do produto e a finalidade, como recomendação); seção 2.3.1.1 (seguir as regras interpretáveis quando o arquivo é obtido); seção 3 (não substitui medidas de segurança) | rfc-editor.org | conferido em 29/11/2026 |
| N3 | A identidade do agente "pode ser examinada" ao aferir a boa-fé; a inobservância do robots.txt "pode integrar a análise da boa-fé" | tese do autor do artigo | Não decorre literalmente de nenhum dispositivo. |
| N4 | O protocolo do robots.txt dirige-se a coletores automatizados | RFC 9309, seção 1 | Não se mediu a consulta ao arquivo pelo Chrome ou pelo Chromium. |

**B.4 Afirmações retiradas ao longo das versões**

Da primeira para a segunda versão: "assinatura digital" (era hash); "aceleração gráfica que todo Chrome tem"; webdriver = false como elemento distintivo; "nenhum Chrome se conecta assim"; "as três medidas existem no programa"; "a vantagem desaparece com o Chrome aberto" como fato; números de memória com unidades misturadas; art. 154-A do Código Penal; "engana o site desatento e não engana o preparado"; tempos da Wikipédia e do Hacker News.

Da segunda para a terceira: "o mesmo protocolo" e "sem conhecer o resultado dos outros" para os três ambientes; "sem nenhuma opção ativada"; "são sinais que um site pode observar" aplicado à interface de automação; "tudo o que veio antes é medição"; "outras propriedades não foram medidas"; "deixaram de ser acessados"; "não alterou a conexão"; "em boa parte porque o Chrome demora mais para iniciar"; "o número do fabricante não se transporta"; "a identidade não é sustentada de forma coerente"; "a ferramenta é lícita"; "virou febre"; MB onde a unidade era MiB; a omissão do brainlegal.ai.

Da terceira para a quarta: "não autorizam inferência estatística"; "vem preenchida com a identidade de um Chrome"; a recomendação jurídica sem a condição de incidência da LGPD.

Da quarta para a quinta: "sem descrever um método que permita comparar os números" (o projeto publica o método); "não verifiquei se o executável oficial a inclui" (o README informa que o pacote padrão não inclui); "do qual saíram os protocolos" (só o primeiro); "a única opção ativa"; "ignorá-las é, portanto, uma desconformidade com o padrão técnico" (a obrigação pressupõe o arquivo obtido); a apresentação do robots.txt desligado como particularidade do Obscura; a omissão do example.com e dos critérios de conclusão; a recomendação de duas opções cujo alcance não havia sido testado; a legenda do quadro; "visível apenas ao operador".

Da quinta para a sexta: a afirmação de que "a documentação" limita a opção de robots.txt a dois modos (a referência de linha de comando e o README divergem); a equiparação do fim acadêmico às exclusões integrais do art. 4º da LGPD; "nos dois sites do quadro" (o quadro tem três); "as leituras individuais das séries locais" (algumas estão no Anexo G); "respostas parciais ou de erro" para o Hacker News; "um navegador comum não consulta esse arquivo"; "os testes confirmaram as três coisas"; "de quem instala e não lê".

Da sexta para a sétima: "A na única tentativa" como fato do relatório (o número vem do registro do autor); "discrepância interna" para o endpoint de descoberta (não comparado com outros navegadores); a redação dos testes complementares no pretérito, que os generalizava; a paráfrase do art. 37 sem a expressão "de tratamento de dados pessoais".

Na versão final: o título "O navegador que se disfarça por padrão" foi substituído por "Quem decide como o seu agente de IA se apresenta?", e a frase que definia o sentido de "disfarce" foi ajustada.
