# Teste independente do Obscura 0.2.7: identidade declarada, robots.txt e opção furtiva

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24729036.svg)](https://doi.org/10.5281/zenodo.24729036)

Material suplementar do artigo **“Quem decide como o seu agente de IA se apresenta?”**, de Eduardo Moreth (em submissão).

*English summary below.*

## O que é

Protocolos, relatórios e roteiros de um teste do navegador sem interface [Obscura](https://github.com/h4ckf0r0day/obscura), versão 0.2.7, pacote padrão para Linux x86_64, executado em 29 de novembro de 2026 em três ambientes:

| Ambiente | Executor | Conteúdo aqui |
| --- | --- | --- |
| A | Claude (Anthropic) | Medições, notas, errata e roteiros (Anexos C e D) |
| B | Grok (xAI) | Relatórios das rodadas 1 e 2, na íntegra (Anexos E e F) |
| C | GPT (OpenAI) | Relatórios das rodadas 1 e 2, na íntegra (Anexos G e H) |

Os três sistemas trabalharam sob a direção do autor. **Não são três replicações cegas**: o ambiente A conheceu os relatórios de B e C entre as rodadas, e as execuções variaram em repetições, roteiros e ferramentas. As diferenças estão listadas no Anexo I.

## Estrutura

```
anexos/
  A_protocolos.md                        protocolos das rodadas 1, 2 e 3 e instrução complementar
  B_conferencia-das-afirmacoes.md        cada afirmação do artigo e onde está sua base
  C_ambiente-A_medicoes-e-notas.md       errata, séries e notas do ambiente A
  D_ambiente-A_roteiros-e-paginas.md     índice dos roteiros do ambiente A
  E/F_ambiente-B_Grok_rodada-1/2.md      relatórios do Grok, sem edição de conteúdo
  G/H_ambiente-C_GPT_rodada-1/2.md       relatórios do GPT, sem edição de conteúdo
  I_diferencas-de-execucao-e-notas.md    diferenças entre ambientes, documentação do projeto, notas editoriais
scripts/ambiente-A/                      roteiros e páginas de teste do ambiente A
```

## Objeto testado

- Pacote: `obscura-x86_64-linux.tar.gz`, tag `v0.2.7` (não a variante `-stealth`).
- SHA-256 do executável `obscura`: `547f9d8a60048983f0e45c310f160d1239575af062af28e4f6755e361f8abcbf`
- SHA-256 do `obscura-worker`: `6956274a7e517666386493962866f95a39ace2f71d864ad2e3bac7640145c311`

Quem repetir o teste deve fixar a versão 0.2.7 e conferir o hash: o endereço de download usado nos protocolos (`releases/latest`) aponta para a versão mais recente.

## Notas importantes

- **Os anexos foram preparados para a versão longa do artigo** (29/11/2026). O Anexo B confere as afirmações dessa versão. O texto submetido é uma versão condensada, cujas afirmações são um subconjunto delas.
- **O material não permite reprodução integral.** Não estão aqui: os pacotes de arquivos gerados no ambiente C, os roteiros internos do ambiente B, as observações individuais de cada série do quadro de desempenho local e o código e os registros de um serviço em nuvem do ambiente A, apagado ao fim do teste.
- Os relatórios de B e C são reproduzidos como recebidos; apenas a formatação foi adaptada. Onde houver divergência, valem a errata do Anexo C e as notas do Anexo I.
- Nenhum protocolo previa contornar proteções de terceiros, e os relatórios não registram tentativa disso.
- Nas leituras de `/proc`, o rótulo “kB” corresponde a KiB.

## Licença

Textos e dados: [CC BY 4.0](LICENSE). Roteiros e páginas em `scripts/`: [MIT](LICENSE-CODE).

## Como citar

Moreth, E. (2026). *Teste independente do Obscura 0.2.7: protocolos, relatórios e dados (material suplementar)* (v1.0.0). Zenodo. https://doi.org/10.5281/zenodo.24729036

Ver também [`CITATION.cff`](CITATION.cff).

---

## English summary

Supplementary material for the article *“Who decides how your AI agent presents itself?”* by Eduardo Moreth (under submission). It contains the protocols, full reports and available scripts of an independent test of the Obscura 0.2.7 headless browser (default Linux x86_64 package, not the `-stealth` variant), run on 29 November 2026 in three environments operated by Claude (Anthropic), Grok (xAI) and GPT (OpenAI) under the author's direction. The runs were **not** blind replications; differences are listed in Annex I.

Central finding: with no identity settings changed, the default package declared Chrome 143 on Windows (User-Agent, platform header and `navigator.platform`) while running on Linux, as the project's documentation describes for its default profile. The material is in Portuguese; the Grok and GPT reports are reproduced without content edits. Full reproduction is not possible from this material alone (see “Notas importantes”).

Texts and data: CC BY 4.0. Scripts: MIT.
