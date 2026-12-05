# PLANO DE MIGRAÇÃO — FONTE ÚNICA (item 1.1 da fila)
## Equipa A Linha da Fé · Diretor-Geral (Agente 0) · 5 de dezembro de 2026
### Preparado ao abrigo da decisão do proprietário de 5/dez/2026 (~10:59) — execução por fases, dentro dos Níveis 1–2 do regime de autonomia

---

## 0. A decisão que este plano executa

O proprietário decidiu (5/dez/2026, ~10:59 — «Ok, aprovado», sobre as recomendações que lhe foram apresentadas):

- **O repositório é a fonte única e viva do site.** A regra provisória da Fase 0 («pipeline congelado; repo = fonte viva») torna-se **permanente**.
- **O pipeline antigo (`split.py`, em `~/workspace/linhadafe-fase3/`, fora do repo) está definitivamente aposentado** — não volta a correr, para nada. Fica arquivado onde está, como peça histórica; não é apagado (apagar seria irreversível e não é preciso).
- **Objectivo da migração:** acabar com a duplicação medida pela Missão 1 e re-medida pelo parecer estrutural em **98,3–99,1%** — hoje, o texto de cada página satélite vive também, verbatim, dentro de `index.html`, e as duas cópias já divergiram no passado (md5 diferentes, parecer da Fase 0). Cada conteúdo passa a existir **uma só vez**, no repo, na sua página canónica; a home deixa de carregar cópias e passa a ligar para as páginas.

**Modelo-alvo (o que "fonte única" significa na prática):**
- Cada satélite (`novenas.html`, `linha-do-tempo.html`, `jesuitas-brasil.html`, `d-sebastiao.html`, `escravidao.html`) é a **página canónica** do seu conteúdo — é lá que o conteúdo vive e se edita.
- A home (`index.html`) mantém o seu papel de porta de entrada (hero, agenda, carrossel, menu, busca, índice A–Z, calendário) mas **deixa de embutir o texto integral das satélites**: as entradas internas que hoje abrem a cópia embutida passam a apontar para a página canónica.
- Editar um conteúdo = editar **um** ficheiro. Nunca mais duas cópias para sincronizar à mão.

**O que este plano NÃO é:** não é a Opção C (cada tópico com URL própria — registada como futuro estratégico, sem trabalho nem data); não muda nenhum texto de conteúdo (só muda **onde** o conteúdo vive); não toca na identidade, na missão nem em qualquer matéria de Nível 3.

---

## 1. Estado anterior (antes/depois — ponto de partida, medido a 5/dez/2026)

| Ficheiro | Bytes (repo, 5/dez) | Nota |
|---|---|---|
| `index.html` | 25.075.293 | Inclui as cópias embutidas das 5 satélites + 52 imagens em base64 (91,2% do peso — item 4.1, tratado depois desta migração) |
| `novenas.html` | 149.736 | Canónica de facto das novenas; a home embute a mesma secção |
| `linha-do-tempo.html` | 122.924 | Idem |
| `jesuitas-brasil.html` | 122.112 | Idem |
| `d-sebastiao.html` | 110.312 | Idem (a mais pequena — piloto) |
| `escravidao.html` | 116.119 | Idem |

- Âncoras das satélites presentes na home (contagem de ocorrências, 5/dez): `linha-do-tempo` ×27, `jesuitas` ×27, `sebastiao` ×17, `escravidao` ×13, `novena-santo-andre` ×3 — a home carrega as secções embutidas e a navegação interna (menu, busca com 236 entradas, índice A–Z) aponta para elas.
- Duplicação hub × satélites: **98,3–99,1%** (medição programática da Missão 1, confirmada pelo parecer estrutural de 4/dez). A Fase 0 mede e mapa a duplicação **secção a secção** antes de qualquer corte (ver Fase 0 abaixo) — nenhum corte se faz sobre a medição agregada.
- Divergências conhecidas entre cópias: o parecer da Fase 0 registou md5 diferentes entre as três cópias do hub; as execuções de 4–5/dez editaram **as duas** superfícies em cada correcção, mas divergências anteriores a 4/dez podem subsistir. **Regra de ouro da migração: onde as cópias divergirem, não se escolhe em silêncio** — a divergência vai ao Agente 4 (e ao especialista da área, se for de fundo); divergência de fundo/doutrina = paragem e escalonamento (ver §4).

---

## 2. Fases

### Fase 0 — Inventário, mapa e salvaguardas (nenhuma alteração ao site)
**Responsável:** Agente 6 (técnico) com Agente 4 (editorial). **Nível 1.**
1. **Salvaguarda integral pré-migração:** tag git `pre-migracao-fonte-unica` sobre o commit vigente + cópia integral do repo (ficheiros servidos) arquivada fora do repo, com checksums. Reversibilidade total garantida antes do primeiro corte.
2. **Mapa da duplicação, secção a secção:** para cada satélite, a lista exacta das secções/âncoras que vivem embutidas na home, com (a) identidade byte a byte ou (b) divergência localizada (diff apresentado ao Agente 4). O mapa é o documento de trabalho de todas as fases seguintes.
3. **Mapa dos apontadores internos:** todas as entradas de menu, busca e índice A–Z que hoje resolvem para cópias embutidas, e o destino canónico que receberão em cada fase.
4. **Registo de divergências:** cada divergência cópia↔canónica classificada (formatação / editorial menor / fundo) e despachada: formatação resolve-se a favor da canónica; editorial menor decide o Agente 4 com registo; fundo pára (ver §4).
- **Critério de saída:** mapa completo + salvaguarda verificada + zero divergências de fundo por resolver (ou escaladas). **Nada no site muda nesta fase.**

### Fase 1 — Piloto: `d-sebastiao.html` (a satélite mais pequena)
**Responsável:** Agente 6; revisão dupla Agente 4 (conteúdo intacto, só muda de sítio) + Agente 6 (técnica). **Nível 2** (alteração ao site, testada e reversível).
1. Remover da home a cópia embutida das secções cuja canónica é `d-sebastiao.html`; os apontadores internos dessas secções passam a ligar à página canónica (com âncora quando aplicável).
2. Commit próprio da fase; push; deploy.
3. **Verificação servida:** download + grep das duas páginas (home sem as secções removidas e a responder 200; `d-sebastiao` intacta e 200); clique-teste aos apontadores (menu/busca/A–Z) para os destinos novos; confirmação de que busca e índice continuam a encontrar os tópicos (agora na canónica).
4. **Registo antes/depois:** bytes da home antes/depois; lista de âncoras removidas e de apontadores reencaminhados.
- **Critério de saída:** piloto verificado no ar, sem perda de conteúdo nem de descoberta interna. Se o piloto revelar um problema de modelo (ex.: a navegação por páginas da home depende estruturalmente das cópias), **pára-se e revê-se o modelo antes de escalar** — o piloto existe para isso.

### Fases 2–5 — Uma satélite de cada vez, por ordem crescente de risco
Mesma disciplina da Fase 1 (mapa → corte → reencaminhamento → commit próprio → verificação servida → registo), nesta ordem proposta pelo Agente 6, confirmável após o piloto:
- **Fase 2:** `escravidao.html` (116 KB).
- **Fase 3:** `jesuitas-brasil.html` (122 KB).
- **Fase 4:** `linha-do-tempo.html` (123 KB; a mais ligada internamente — 27 ocorrências na home — por isso depois das simples).
- **Fase 5:** `novenas.html` (150 KB; por último por ser a mais viva sazonalmente — ciclo de dezembro a decorrer: Santo André até 24/dez, Novena de Natal 16–24/dez; **a fase 5 só corre fora de janela litúrgica activa das novenas** ou com cuidado redobrado e verificação imediata, à escolha do Diretor-Geral com o Agente 4).

### Fase 6 — Fecho e limpeza
1. Home sem nenhuma cópia embutida de satélite: verificação final por grep de âncoras e por amostragem de texto das 5 canónicas contra a home (meta: 0% de duplicação de texto de satélites na home).
2. Actualização do `sitemap.xml`/metadados se algum destino tiver mudado de forma (não se prevê mudança de URLs — as canónicas já são os URLs públicos).
3. Registo de fecho no registo de decisões + diário: bytes antes/depois da home, inventário final, e declaração formal: **fonte única em vigor; `split.py` aposentado** (com nota de arquivo).
4. **Desbloqueios registados:** item 4.1 (extracção das imagens, 25 MB → ~2–3 MB) fica pronto a arrancar pelo parecer do Agente 6 — a home, já sem o texto duplicado, fica com o peso quase só nas imagens em base64; a **preparação da Opção B** (item 1.2) entra na Fase 1 do plano da casa, como decidido.

---

## 3. Disciplina de cada fase (inegociável)

- **Um commit por fase**, com mensagem que nomeia a fase e a satélite; nunca misturar migração com correcções de conteúdo no mesmo commit.
- **Conteúdo não se edita na migração** — move-se. Qualquer vontade de "aproveitar e corrigir" vira item separado, pelo funil normal.
- **Revisão dupla onde o conteúdo é tocado:** o Agente 4 revê o diff de cada fase antes do push (quem executa não é o único a validar); temas da lista de revisão dupla da carta seguem a regra da carta.
- **Verificação servida em cada fase** (download + grep sobre linhadafe.com, seguindo o redirect para `www`), nunca só leitura local.
- **Reversibilidade:** cada fase reverte com `git revert` do seu commit; a salvaguarda da Fase 0 cobre o desastre total.
- **Antes/depois registados** em cada fase (bytes, âncoras, apontadores) no diário da equipa e, no fecho, no registo de decisões.
- **Ritmo:** as fases correm nos ciclos diários da equipa (regime contínuo), uma de cada vez, sem pressa artificial — a migração é trabalho de fundo da Fase 1 da casa, não uma emergência.

## 4. Paragens obrigatórias (escalonamento)

Uma fase **pára e escala** ao proprietário, no formato completo (problema preciso → especialistas consultados → alternativas avaliadas → recomendação fundamentada → por que precisa dele), se:
- aparecer uma **divergência de fundo ou doutrinária** entre a cópia embutida e a página canónica (escolher qual o texto que fica seria uma decisão de conteúdo, não de migração);
- o piloto (ou qualquer fase) revelar que o modelo exige um **passo irreversível** ou uma mudança de URLs com perda (matéria de Nível 3);
- for preciso tocar em **identidade/missão** ou em qualquer item fora do âmbito desta decisão.

Fora destes casos, a migração executa-se dentro dos Níveis 1–2 sem pedir palavra fase a fase — foi para isso que a decisão de fonte única foi tomada.

## 5. Primeira fase (arranque imediato)

**Fase 0 — inventário, mapa e salvaguardas** — arranca no próximo ciclo diário da equipa: tag + cópia de salvaguarda verificada, mapa secção a secção das 5 satélites contra a home, mapa dos apontadores internos e registo de divergências classificado. Nenhuma alteração ao site. O resultado da Fase 0 é reportado no relatório diário e fica arquivado como anexo a este plano.

— Diretor-Geral (Agente 0), Equipa A Linha da Fé · 5/dez/2026
