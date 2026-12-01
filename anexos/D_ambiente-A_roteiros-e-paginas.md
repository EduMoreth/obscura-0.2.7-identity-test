# Anexo D. Ambiente A (Claude): roteiros e páginas de teste

Os roteiros e as páginas usados no ambiente A (Claude) estão em [`scripts/ambiente-A/`](../scripts/ambiente-A/), um arquivo por item, com o conteúdo reproduzido do anexo original. Os caminhos locais foram mantidos como executados.

| Arquivo | Uso |
| --- | --- |
| `measure.py` | Tempo de parede e pico de PSS do grupo de processos (rodada 1, páginas locais) |
| `pw.py` | Roteiro de 10 operações com Playwright (rodada 1) |
| `cdpid.py` | Identidade no modo servidor: `/json/version` e leitura na página (rodada 2) |
| `hdr.py` | Servidor local que grava os cabeçalhos recebidos |
| `prox.py` | Proxy local que registra a primeira linha de cada pedido (T1, rastreadores) |
| `rw.sh` | Tempos, tamanhos de saída e TLS em sites reais, Obscura e Chrome (rodada 2) |
| `srv3.py`, `srvnav.py` | Servidor e navegação por Playwright da rodada 3 (T6 e T7) |
| `comandos_T6_T7.sh` | Comandos de T6 e T7 como digitados na sessão |
| `obscura_help_excerpt.txt` | Trecho da saída de `obscura --help` (versão 0.2.7) |
| `site/` | Páginas de teste (`static`, `js`, `form`, `probe`, `trk`) e `data.json` |

**Observações**

A primeira medição em rede aberta do ambiente A (detectores e tempos sem comparação com o Chrome) foi feita por uma função temporária no Railway que executava os mesmos comandos "obscura fetch" descritos no Anexo C. Essa função foi apagada ao fim do teste e seu código não é reproduzido aqui. O roteiro `rw.sh` é o da segunda medição, que comparou o Obscura com o Chrome.

Os laços de comandos de T1, T2, T3, T6 e T7, o teste de espera e a leitura de memória do modo servidor foram digitados na sessão e não estão reunidos em um roteiro único. As páginas e os utilitários desta pasta são os que eles usaram.

Na extração do documento original, foram removidas as linhas vazias que o editor de texto havia inserido entre as linhas de código; o conteúdo das linhas não foi alterado.
