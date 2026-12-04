# REGISTO DE DECISÕES — A Linha da Fé
Mantido pelo Diretor-Geral, conforme o Protocolo de Governança (`~/workspace/PROTOCOLO-GOVERNANCA.md`), secção 9.

## 2026-12-04 — Constituição da equipa permanente
- **Proposta:** criar uma equipa permanente de 7 agentes especializados para o projecto (texto do proprietário + recomendações do ChatGPT, conversa chatgpt.com/c/6b12e913-b568-83e9-916e-d295f750cf21).
- **Decisão do proprietário:** aprovada — "vai ser sempre a mesma"; frequências e implantação valem pelo ORIGINAL da conversa, tal e qual.
- **Escopo autorizado:** carta em `EQUIPE.md`; jobs periódicos `linhadafe-equipa-diaria` e `linhadafe-equipa-segunda` (ciclos mensal/trimestral/anual na primeira segunda-feira).

## 2026-12-04 — Missão 1 (auditoria inicial): CONCLUÍDA
- **Resultado:** Nível 3 de 5; relatório em `auditoria/relatorio-auditoria-inicial-2026-12-04.md`. Substância forte (0 erros em 30+ verificações), arquitectura fraca (duplicação 99%, home 25 MB, descoberta fraca, marcação epistémica desigual, Antífonas do Ó 17–24→17–23).
- **Pendência:** Fase 0 — RESOLVIDA em 4/dez/2026: bloco de 8 executado e verificado no ar (commit 9d9439a); item 3 adiado pelo proprietário.

## 2026-12-04 — Peças datadas: Imaculada Conceição e Guadalupe
- **Proposta:** sugestões do vigia editorial (destaque próprio para 8/dez; cobertura para 12/dez).
- **Decisão do proprietário:** "Preparar e publicar as duas nas datas" — aprovadas.
- **Escopo autorizado:** preparação e publicação na véspera (Imaculada 7/dez; Guadalupe 11/dez), dentro da régua, com confirmação no ar. Jobs `linhadafe-imaculada-conceicao` e `linhadafe-guadalupe` (suspensos durante a reorganização das equipas; reactivados na implantação, 4/dez).

## 2026-12-04 — Protocolo Permanente de Governança adoptado
- **Decisão do proprietário:** protocolo aprovado e permanente para os dois projectos (ficheiro `~/workspace/PROTOCOLO-GOVERNANCA.md`).

## 2026-12-04 — Parecer da Fase 0 (9 correcções pontuais): APRESENTADO, decisão pendente
- **Proposta:** executar a Fase 0 da auditoria inicial — as 9 correcções pontuais de facto/contradição (§5 do relatório), numa sessão editorial, sem escrita nova.
- **Parecer da equipa:** `auditoria/parecer-fase-0-2026-12-04.md` (formato §8 do Protocolo). As 9 correcções foram verificadas pelos Agentes 1, 2, 3, 4 e 6 e estão todas factualmente confirmadas; a verificação corrigiu a própria auditoria em dois pontos (item 7: a frase defeituosa é a de fecho, não a introdutória, e o parágrafo vizinho já está correcto — e item 9: não existe "Testimonium" no site, a correcção é uma reescrita) e fixou o âmbito exacto dos itens 1 (só a frase do corpo; hub + `novenas.html`) e 8 (três formulações). Viabilidade: viável com condições (anexo de redacções exactas; edição em todas as cópias do repo com registo por correcção; `split.py` congelado até à Fase 1; item 1 primeiro, por sazonalidade — Antífonas a partir de 17/dez).
- **Recomendação da equipa:** aprovar os itens 1, 2, 4, 5, 6, 7, 8 e 9 num só bloco, nas condições do parecer; decidir o item 3 (harmonização cronológica) em separado, com a formulação recomendada (intervalo c. 2000–1800 a.C. etiquetado, sem vencedor único).
- **Sugestão proactiva (§12):** uma, do Agente 6, prioridade ALTA — as três cópias do hub já divergiram (md5 diferentes); correr o `split.py` hoje destruiria conteúdo de 2–4/dez que só existe no repo. Regra proposta "pipeline congelado; o `index.html` do repo é a fonte viva do hub até à Fase 1", já incorporada como condição do bloco.
- **Decisão do proprietário:** (A) APROVADA em 4/dez/2026 — "Aprovo o bloco de 8; o item 3 fica para depois": execução e publicação do bloco de 8 itens (1, 2, 4, 5, 6, 7, 8, 9) nas condições do parecer. (B) Item 3 ADIADO pelo proprietário — não executado.
- **Alterações realizadas:** ver entrada de execução abaixo.

## 2026-12-04 — Fase 0, bloco de 8: EXECUTADO e VERIFICADO NO AR (Etapa C)
- **Execução:** Diretor-Geral (Agente 0), pelas redacções exactas do Anexo do parecer; item 1 primeiro (sazonal). `split.py` NÃO foi corrido (congelado); edição manual em todas as cópias do repo.
- **Revisão independente:** Agente 4 (Editor-Chefe) reviu o diff completo por comparação de tokens — os 8 itens APPROVED, item 3 confirmado ausente, zero danos colaterais (22 loci) — **CLEARED FOR COMMIT**.
- **Commit:** `9d9439a` (main, push confirmado; 5 ficheiros, 22 inserções/22 supressões).
- **Registo por correcção (ficheiros tocados):**
  - Item 1 (Antífonas 17–23, só corpo): `index.html`, `novenas.html` — frase das Fontes ("17 a 24… preparação imediata") intacta nos dois.
  - Item 2 (Bonifácio/*Representação*): `index.html`, `linha-do-tempo.html`.
  - Item 4 (Pantocrator, 2 substituições distintas): `index.html` apenas.
  - Item 5 (Templo c. 370 anos): `index.html`, `linha-do-tempo.html`.
  - Item 6 (Canudos, título + Fontes): `d-sebastiao.html`, `index.html`.
  - Item 7 (*In Plurimis*, só frase de fecho): `escravidao.html`, `index.html` — parágrafo correcto da l. 1169 intocado.
  - Item 8 (identificação contestada, 3 formulações): `d-sebastiao.html` (corpo + Fontes), `index.html` (corpo + Fontes + marco), `linha-do-tempo.html` (marco).
  - Item 9 (Josefo, reescrita corpo + Fontes): `index.html` apenas.
- **Verificação servida (4/dez/2026, descarga directa de www.linhadafe.com):** home (25.050.188 bytes) com todas as strings corrigidas presentes e todas as erradas ausentes (incl. "por quase mil anos", "mais antiga que chegou até nós", "Roma saudou a abolição", "nunca houve certeza" = 0); satélites `/novenas`, `/linha-do-tempo`, `/d-sebastiao`, `/escravidao` igualmente verificadas, string a string.
- **Pendências:** item 3 (harmonização cronológica) — adiado, aguarda decisão separada do proprietário; Fase 1 (fonte única/governação) — por decidir.

## 2026-12-04 — Item 3 (cronologia bíblica Abraão/Êxodo): VERIFICAÇÃO APRESENTADA, decisão pendente
- **Pedido do proprietário:** verificar agora o item 3 adiado — Etapa A apenas, sem alterações ao site.
- **Levantamento (Diretor-Geral):** a divergência vive em **oito loci**, não três: Abraão em `index.html` l. 5060 (tabela `#consulta`: «c. séc. XIX a.C.»), l. 5100 (`#eras`: «c. 1800 a.C.»), Linha do Tempo nos dois ficheiros («c. 2000–1700 · datas tradicionais, aproximadas»; marco «c. 2000»), l. 7501 (cartão do Judaísmo: «c. séc. XIX»), ll. 11342/11471 (`#arvore-abraao` e suas Fontes: «c. 1800» ×2); Êxodo em `#eras` («c. 1300–1000») e na Linha do Tempo (bloco «séc. XIII–XI»; marco «c. 1250 · data tradicional»). Correcção ao parecer: as Fontes da l. 11471 são de `#arvore-abraao`, não de `#judaismo`; corpo de `#judaismo`, verbete `#abraao` e lição `#moises-exodo` não contêm datações numéricas.
- **Verificação (Agentes 1 e 2, convergentes):** nenhum valor de Abraão é falso (todos dentro do arco tradicional c. 2100/2000–1700; o problema é divergência interna); a Igreja não define data nenhuma (CIC §§ 59–64 sem anos) — liberdade cronológica; classificações honestas: Abraão **TRADICIONAL** (primária)·ESTIMADA (secundária); Êxodo baixo (séc. XIII) **ESTIMADA·CONTROVERSA**; Êxodo alto (c. 1446, 1Rs 6,1; LXX 440 → c. 1406) **TRADICIONAL·CONTROVERSA**; única âncora DOCUMENTADA: Estela de Merneptah (c. 1208). Problemas reais: o rótulo «data tradicional» do marco c. 1250 está errado (1250 é a datação estimada) e as caudas «até 1000 a.C.»/«séc. XI» estão fora se lidas como data do Êxodo.
- **Recomendação final da equipa:** pessoa de Abraão com um só intervalo em todo o site, «c. 2000–1800 a.C.» (TRADICIONAL); era patriarcal pelo modelo já existente na Linha do Tempo, «c. 2000–1700» (A3 intocado; A2 alinhado); Êxodo «c. 1270–1250 a.C. · datação baixa, estimada» (não 1250 isolado), com a datação alta registada com o fundamento no corpo do marco e, com a variante da LXX, na nota metodológica (locus novo E2b). Redacções exactas locus a locus no dossier.
- **Dossier:** `auditoria/verificacao-item-3-cronologia-2026-12-04.md`.
- **Decisão do proprietário:** APROVADA em 4/dez/2026 — "Aprovo tudo em bloco, incluindo a nota nova E2b": todas as redacções harmonizadas da secção 5 do dossier, incluindo o locus novo E2b. Execução na entrada seguinte.

## 2026-12-04 — Item 3 (cronologia bíblica): EXECUTADO e VERIFICADO NO AR (Etapa C)
- **Execução:** Diretor-Geral (Agente 0), pelas redacções exactas da secção 5 do dossier de verificação; nenhum locus divergiu do texto citado no dossier (sem paragens nem adaptações). `split.py` NÃO foi corrido (congelado); edição manual em todas as cópias do repo.
- **Revisão independente:** Agente 4 (Editor-Chefe) reviu o diff completo locus a locus — A1, A2, A4, A5, A6, E1, E2 e E2b APPROVED; A3 confirmado INTOCADO; zero colaterais (8 hunks em `index.html`, 2 em `linha-do-tempo.html`); HTML válido — **CLEARED FOR COMMIT**.
- **Commit:** `cf72fcc` (main, push confirmado; 2 ficheiros, 12 inserções/10 supressões).
- **Registo por locus (ficheiros tocados):**
  - A1 («c. 2000–1800 a.C.», tabela `#consulta`): `index.html`.
  - A2 (título `#eras` — «tempos das origens, sem data · os Patriarcas: c. 2000–1700 a.C. · datas tradicionais, aproximadas»): `index.html`.
  - A4 (cartão do Judaísmo — «Aliança com Abraão (c. 2000–1800 a.C.)…»): `index.html`.
  - A5 (`#arvore-abraao` — «c. 2000–1800 a.C. · A raiz comum»): `index.html`.
  - A6 (Fontes de `#arvore-abraao` — «Abraão, c. 2000–1800 a.C. (cronologia tradicional aproximada);…», resto intacto): `index.html`.
  - E1 (título `#eras` — «c. séc. XIII–XI a.C. · do Êxodo à era dos juízes»): `index.html`.
  - E2 (marco do Êxodo — «c. 1270–1250 a.C. · datação baixa, estimada» + frase que regista a datação alta, c. 1446/1Rs 6,1): `index.html`, `linha-do-tempo.html`.
  - E2b (NOVO — item «O Êxodo tem duas datações em disputa» na nota «Como ler as datas — com honestidade», com Merneptah c. 1208 e a variante da LXX, 440 → c. 1406): `index.html`, `linha-do-tempo.html`.
  - A3 (bloco dos Patriarcas, modelo da casa): INTOCADO nos dois ficheiros, por decisão expressa.
- **Verificação servida (4/dez/2026, descarga directa de www.linhadafe.com):** home (25.050.945 bytes) e `/linha-do-tempo` com todas as strings novas presentes («c. 2000–1800 a.C.» ×4 na home; E2 e E2b nos dois ficheiros) e todas as divergentes antigas a 0 («c. 1800 a.C.», «c. séc. XIX a.C.», «c. 1300 – 1000 a.C.», «c. 1250 a.C. · data tradicional»); A3 intacto no ar.
- **Pendências:** Fase 0 fica INTEGRALMENTE executada (bloco de 8 + item 3). Fase 1 (fonte única/governação) — por decidir.

## 2026-12-04 — Favicon invisível no Google: achado do proprietário, correcção atribuída à sessão de segunda-feira (Agente 6)
- **Achado (reportado pelo proprietário, com captura de ecrã):** nos resultados de pesquisa do Google para "linhadafe", o site aparece com o globo genérico em vez do seu favicon (a cruz vermelha).
- **Diagnóstico verificado ao vivo (Muse, 4/dez/2026 — não re-derivar):** o favicon existe APENAS como URIs `data:` inline nos cabeçalhos das páginas (ico/svg/png + apple-touch-icon). Os navegadores mostram-no nos separadores, mas o Google Search não usa ícones `data:` — vai buscar ficheiros reais. `GET https://linhadafe.com/favicon.ico` → 308 para www → **404 Not Found**; também não existe ficheiro de favicon na raiz do repo. Daí o globo genérico.
- **Âmbito da correcção (Agente 6, sessão semanal de segunda-feira 7/dez/2026, com consolidação do Diretor-Geral):** gerar ficheiros reais a partir da marca da cruz vermelha existente e publicar na raiz do site — `favicon.ico`, PNGs (incl. múltiplo de 48×48 para o Google; 192/512 se aplicável), `apple-touch-icon.png` e o SVG como ficheiro; apontar os links de ícone de TODAS as páginas para os URLs reais, de forma consistente (`index.html`, `novenas.html`, `linha-do-tempo.html` e páginas satélite — o repo é a fonte viva; `split.py` permanece congelado). Verificar servido (200 + content-type correcto em `/favicon.ico`). Sem alterações de conteúdo. Nota: o Google só actualiza o resultado na próxima passagem do robô (dias, não imediato).
- **Decisão do proprietário:** "Deixa para a equipa na segunda-feira" — correcção atribuída à sessão de segunda-feira 7/dez/2026; nada se altera hoje.
- **Estado:** REGISTADO — aguarda execução segunda-feira.
