# MAPA DA MIGRAÇÃO — FASE 0 (item 1.1, fonte única)
## Equipa A Linha da Fé · Agente 6 (técnico) com Agente 4 (editorial) · Diretor-Geral (00) · 6 de dezembro de 2026
### Execução da Fase 0 do `plano-migracao-fonte-unica-2026-12-05.md` — NENHUMA alteração ao site nesta fase

---

## 1. Salvaguardas (verificadas antes de qualquer corte futuro)

- **Tag git:** `pre-migracao-fonte-unica` criada sobre o commit vigente `9979d8f` («Destaques: Leão XIV no Angelus do II Domingo do Advento (6/dez/2026)»).
- **Cópia integral fora do repo:** `~/workspace/linhadafe-salvaguarda/pre-migracao-2026-12-06/` — as 6 páginas públicas + `sitemap.xml` + `robots.txt`, com `SHA256SUMS.txt` (sha256 de cada ficheiro, gerado e conferido nesta corrida).
- **Verificação servida de partida (6/dez/2026):** as 6 páginas, `sitemap.xml`, `robots.txt` e `/favicon.ico` servem **200** em linhadafe.com, e os tamanhos servidos são **byte a byte iguais aos do repo** (home 25.078.732 B — cresceu 3.439 B face a 5/dez pelo slide do vigia de hoje; satélites inalteradas: novenas 150.066 · linha-do-tempo 123.254 · jesuitas-brasil 122.442 · d-sebastiao 110.642 · escravidao 116.449).

## 2. Mapa da duplicação, secção a secção

Método: extracção das secções `<section id=…>` de cada satélite e da cópia embutida homónima na home, com comparação (a) exacta, (b) normalizada e (c) **só de texto** (tags removidas). O texto é o que decide divergência de fundo; o HTML regista as diferenças esperadas de contexto.

| Satélite (canónica) | Secção | Bytes satélite | Bytes cópia na home | Texto idêntico? | Natureza das diferenças de HTML |
|---|---|---:|---:|---|---|
| `d-sebastiao.html` | `#d-sebastiao` | 21.181 | 538.008 | **SIM** | H1 (satélite) vs H2 (home); links da satélite para páginas (`/linha-do-tempo`, `/jesuitas-brasil`) vs âncoras (`#…`) na home; imagem em `assets/…webp` na satélite vs **base64 embutida** na home (é a diferença de bytes) |
| `escravidao.html` | `#escravidao` (+ sub-id `#escravidao-sombra`) | 26.935 | 26.891 | **SIM** | Idem: H1/H2 e links página vs âncora |
| `jesuitas-brasil.html` | `#jesuitas-brasil` (+ sub-ids `#carta-caminha`, `#nobrega`, `#azpilcueta`, `#anchieta`, `#staden`) | 32.930 | 1.451.653 | **SIM** | Idem + 2 imagens em `assets/` vs base64 na home |
| `linha-do-tempo.html` | `#linha-do-tempo` (+ `#voce-esta-aqui`, só na satélite como id próprio) | 33.786 | 32.566 | **SIM** | Idem: H1/H2 e links absolutos vs âncoras |
| `novenas.html` | `#novenas` (+ 24 sub-ids de dias/finais das três novenas) | 50.344 | 50.259 | **NÃO — 1 frase** (ver §4, D-1) | H1/H2 implícito, links página vs âncora |
| `novenas.html` | `#advento` | 10.204 | 10.116 | **SIM** | Só links: absolutos na satélite, âncoras na home |

**Leitura do mapa:** a duplicação é de **texto integral** nas 5 satélites — cada secção canónica vive uma segunda vez, completa, dentro da home. As diferenças de HTML são sistemáticas e mecânicas (nível do título, forma dos links, imagens base64 vs ficheiro) — não são divergências editoriais. A excepção única é D-1 (§4).

**Nota sobre `#advento`:** a secção Advento vive dentro de `novenas.html` (segunda secção dessa página) e embutida na home. Não é uma sexta satélite; na Fase 5 (novenas) o seu destino decide-se com o resto da página — registado aqui para não se perder.

## 3. Mapa dos apontadores internos (home → cópias embutidas)

Contagem de `href="#<secção>"` na home servida (menu, busca, índice A–Z e prosa somados) — é este o conjunto que cada fase terá de reencaminhar para a página canónica:

| Destino embutido | `href="#…"` na home | Destino canónico após a fase |
|---|---:|---|
| `#linha-do-tempo` | 24 | `/linha-do-tempo` |
| `#jesuitas-brasil` | 19 | `/jesuitas-brasil` |
| `#d-sebastiao` | 12 | `/d-sebastiao` |
| `#advento` | 12 | (com a Fase 5 — ver nota no §2) |
| `#novenas` | 10 | `/novenas` |
| `#escravidao` | 7 (+1 para `#escravidao-sombra`) | `/escravidao` (sombra: `/escravidao#escravidao-sombra`) |

Sub-âncoras com apontadores próprios na home: novenas — `#novena-sao-jose` ×2, `#novena-sao-jose-final` ×3, cada dia de novena ×1 (os dias de Santo André e a âncora `#novena-santo-andre` têm **0** apontadores directos — chega-se por `#novenas`); jesuítas — `#anchieta` ×6, `#carta-caminha` ×2, `#azpilcueta` ×2, `#nobrega` ×1, `#staden` ×1. Na migração, cada sub-âncora passa a `/pagina#sub-ancora` na mesma fase da sua secção-mãe.

## 4. Registo de divergências (classificação do Agente 4)

- **D-1 — `#novenas`, frase de fecho das Fontes (EDITORIAL MENOR, contextual — NÃO é divergência de fundo).**
  - Satélite (canónica): «Esta página de Novenas foi pensada para crescer com todas as novenas da família.»
  - Cópia na home: «Esta mesma novena está também a ser reunida na página dedicada Novenas, pensada para crescer com todas as novenas da família.»
  - **Despacho do 04:** as duas frases dizem o mesmo facto, cada uma na voz do sítio onde está (a cópia avisa que existe a página dedicada; a canónica fala de si). Não há facto, data, fonte nem doutrina em disputa. Na Fase 5, ao remover a cópia, **fica o texto da canónica** e nada se perde. Registada, despachada, **não bloqueia nenhuma fase** — em especial não bloqueia o piloto.
- **Divergências de fundo/doutrina: ZERO.** Nenhuma secção difere em factos, datas, nomes, fontes ou formulação doutrinária entre a cópia e a canónica. O critério de paragem do plano (§4 do plano) **não foi accionado**.

## 5. Critério de saída da Fase 0 — CUMPRIDO

Mapa completo (§§2–3) + salvaguarda verificada (§1) + zero divergências de fundo por resolver (§4). **Nada no site mudou nesta fase.**

**Próxima fase (no ciclo diário seguinte): Fase 1 — piloto `d-sebastiao`** (a satélite mais pequena, texto 100% idêntico, 12 apontadores para reencaminhar): remover da home a cópia embutida de `#d-sebastiao`, reencaminhar os apontadores para `/d-sebastiao`, commit próprio, verificação servida. A imagem base64 dessa secção na home sai com a cópia — redução esperada da home ≈ 517 KB nessa fase.

— Agente 6 com Agente 4, consolidação do Diretor-Geral (00) · 6/dez/2026
