# Anexo I. Diferenças de execução, documentação do projeto e notas editoriais

**I.1 Diferenças de execução entre os ambientes**

| **Aspecto** | **Ambiente A (Claude)** | **Ambiente B (Grok)** | **Ambiente C (GPT)** |
| --- | --- | --- | --- |
| Relação com os protocolos | Ensaio exploratório antes de A.1; segunda rodada depois de ler os relatórios de B e C | Executou A.1 e A.2; recebeu a instrução A.3 | Executou A.1 e A.2 |
| Máquinas | Local (2 vCPU) para os testes locais; dois serviços em nuvem (Railway, Singapura) para rede aberta | Uma máquina (2 vCPU) | Uma máquina (9 vCPU), com rede por proxy que termina TLS |
| Navegador de comparação | Chrome for Testing 153.0.8010.12 (local e no segundo serviço em nuvem); ausente na primeira rodada em rede | Chromium 153.0.8010.52 | Chrome 158 informou a versão e abortou ao navegar |
| Coletor de memória | Soma o grupo de processos; pausa de 10 ms após cada varredura; Chrome com diretório de perfil reaproveitado | Informa medir a árvore de processos; roteiro não reproduzido | Árvore por PPID, incluindo o invólucro de isolamento bubblewrap, também contado no tempo |
| Playwright | 1.63.0; Obscura por CDP, Chrome lançado diretamente; falha repetida em nova execução do roteiro, sem arquivo de saída anexado | 1.65.1; roteiro não reproduzido | 1.62.0; sem comparação |
| Teste de espera (--wait 2) | 1 tentativa, segundo o registro do autor | 6 tentativas | 6 tentativas |
| Tempos externos da primeira rodada | Sem espera fixa, sem comparação | Com espera fixa de 8 s no Obscura | Com espera fixa de 8 s e rede intermediada |
| T1 (rastreadores) | Página por HTTP local; proxy encaminha o host local | Página por HTTP local; proxy encaminha o host local | Página por file://, depois de seis tentativas por HTTP que não carregaram |
| T2 (propriedades) | 20 processos por modo; larguras não tabuladas | 30 por modo | 30 por modo |
| T3 (fuso) | Variável removida e Asia/Tokyo; o ambiente tinha America/Sao_Paulo | Três condições | Três condições; fuso do sistema documentado |
| T4 (modo servidor) | Endpoint, página e cabeçalho | Endpoint e cabeçalho; leitura por JavaScript não executada | Endpoint, página e cabeçalho na mesma navegação |
| T5 (tempo e TLS) | Tempos e respostas do serviço de TLS obtidos; rota sem intermediário não comprovada; bytes medidos em chamadas separadas, só para o Obscura sem a opção e para o Chrome; sem trechos das saídas divergentes | Executado depois da instrução A.3 | Não executado |
| Teste de robots.txt | Terceira rodada (T7), quatro modos menos mcp | Não executado | Primeira rodada, modo fetch, um caso |
| T6 (troca do identificador) | Terceira rodada | Não executado | Não executado |

**I.2 Documentação do projeto consultada pelo autor**

Lida na tag v0.2.7 do repositório h4ckf0r0day/obscura (commit 0ecc41770da5c5300227dd83a15bfa1e5100d5d4) e no repositório h4ckf0r0day/obscura-benchmark (commit 2d7bc304fbb7ebefc44f770938192e3cede87dbd), em 29/11/2026.

- README, tabela de arquivos de distribuição: o arquivo sem sufixo tem renderização e não tem transporte furtivo; os arquivos "-stealth" e "-no-render-stealth" têm.

- README, tabela de opções da seção "obscura serve": "--obey-robots | off | Respect robots.txt". A referência de linha de comando, abaixo, diz outra coisa.

- docs/CLI-reference.md: "--obey-robots applies to fetch and scrape."

- docs/Configure-stealth-and-proxies.md: "The default profile uses a Windows Chrome identity. --user-agent overrides the User-Agent; it does not change the host operating system or TLS profile."

- Mesmo guia: não há renderizador gráfico entre os perfis, e canvas.getContext('webgl') retorna null; "Default is Europe/Berlin", ajustável pela variável OBSCURA_TIMEZONE; "A single stable profile is used by default".

- Mesmo guia: o recurso furtivo completo exige um arquivo "-stealth" ou "-no-render-stealth".

- obscura-benchmark, compare/README.md: memória medida como "GNU time -v maximum resident set size", mediana de execuções validadas, com processo frio por página.

- Histórico do repositório: o primeiro commit (2e5d63cc353e1f018addd2722cb8539b618f66c5) é de 13/04/2026.

Não conferido pelo autor em fonte oficial: o texto da seção 10.1.5 da RFC 9110, citado em uma das revisões externas. Por isso não consta do artigo.

**I.3 Notas editoriais sobre os Anexos E a H**

Os relatórios são mantidos sem edição. Registram-se os pontos em que devem ser lidos com cautela.

- Anexo E, parte 5: o ambiente B não extraiu os alertas de codecs de vídeo nem a reprovação de webdriver no bloco fpscanner da página bot.incolumitas.com, registrados em A e em C; também não obteve IP ou provedor no texto dos detectores.

- Anexo E, § 3 ("Nada. Todas as partes especificadas foram executadas"): todas as partes tiveram tentativa de execução, mas alguns resultados pedidos não foram obtidos, e vários roteiros são apenas descritos.

- Anexo E, parte 4 ("Obscura sem opções"): na sonda local, significa ausência de configuração de identidade, com o acesso local liberado.

- Anexo E, § 4: a leitura de que o fingerprint "não é estável entre execuções" como divergência da ajuda não é compartilhada pelo Anexo G, § 8. Consistência interna de um perfil e igualdade entre execuções são propriedades distintas.

- Anexo E, parte 5 ("O ja3_hash muda com --stealth"): há uma amostra por modo; os dados não isolam um efeito da opção.

- Anexo F, ambiente ("Confirmação de ausência de proxy terminador de TLS"): os JA4 distintos são compatíveis com conexão direta nas rotas examinadas; não estabelecem a topologia de todas as conexões.

- Anexo F, T4: a leitura por JavaScript no modo servidor não foi executada.

- Anexo F, T5: há trechos de saída apenas para duas execuções do Chromium; as transcrições pareadas das saídas divergentes não estão completas.

- Anexo G, § 6: o JA4 recebido pelo ambiente C é o de uma conexão intermediada e coincide com o do Chromium medido em B; não é atribuível ao Obscura.

- Anexos G e H: remetem a pacotes de arquivos que não integram este documento.
