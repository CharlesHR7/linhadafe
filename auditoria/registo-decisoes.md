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

## 2026-12-04 — Avaliação da estrutura do site (organização dos tópicos, coerência, entrega): PARECER §8 APRESENTADO (Etapa A, decisões pendentes)
- **Pedido do proprietário:** "eu gostaria de saber se é possível a equipa da Linha da Fé fazer uma avaliação da estrutura do site, sobre a organização dos tópicos, se está fazendo sentido e se entrega o que o site propõe." — aceite como Etapa A (análise e propostas; nenhuma reestruturação, nenhuma alteração ao site).
- **Método:** medição programática do site real (repo-fonte) e verificação ao vivo, 4/dez/2026, construindo sobre a Missão 1 e actualizando-a: o site corre hoje em modo de páginas por JavaScript (a Missão 1 descrevera página única rolável), com menu completo, busca (236 entradas) e índice A–Z — descoberta interna melhor do que o registado; descoberta externa mantém o diagnóstico.
- **Factos centrais medidos:** 108 secções numa home de 25.050.945 bytes; três sistemas de organização sobrepostos (Partes × Curso × categorias do menu) sem hierarquia declarada; ordem física com 39 mudanças de categoria e Partes nas posições 40/41/89; Parte II com 4 verbetes contra 44 secções "Fundamentos" fora dela; módulos 7–8 do Curso (lições 37–43) fisicamente depois de "Fontes"; duplicação hub × satélites re-medida em 98,3–99,1%; home sem meta description/canonical/OG/JSON-LD; `robots.txt` 404 ao vivo; satélites sem H1 nem menu, em circuito fechado; links internos apontam para as cópias embutidas, nunca para as páginas satélite.
- **Veredictos:** (1) Organização — faz sentido à superfície (consulta), não na estrutura (documento por acréscimo). (2) Coerência — parcial: o modelo "dois modos, um só conteúdo" cumpre-se; tensões no título "Heróis" (11 verbetes de heróis num acervo de catequese) e na vista inicial abrir com a promoção do livro; a "linha" tem elos em falta (lacunas da Missão 1 §4). (3) Entrega — dentro do site, sim; para fora, não (6 URLs perante o Google; porta de entrada de 25 MB).
- **Problemas estruturais priorizados:** E1 duplicação (CRÍTICO) · E2 descoberta externa (CRÍTICO) · E3 home 25 MB (ALTO) · E4 três sistemas sem hierarquia (ALTO) · E5 Parte II raquítica (ALTO) · E6 pares duplicados santos/concilios (MÉDIO) · E7 satélites sem navegação (MÉDIO) · E8 módulos 7–8 depois de Fontes (MÉDIO) · E9 livro à entrada (BAIXO) · E10 favicon 404 (BAIXO, já em correcção agendada).
- **Alternativas:** A — só a camada de descoberta (dias; recomendada já) · B — A + harmonização dos três sistemas (após decisão de fonte única) · C — reestruturação em URLs próprias (= Fase 4 da Missão 1; decisão estratégica exclusiva do proprietário, sem data recomendada).
- **Parecer:** `auditoria/parecer-estrutura-organizacao-2026-12-04.md`.
- **Decisões pendentes do proprietário:** (1) aprovar a Opção A — RESOLVIDA na entrada seguinte; (2) mandar preparar ou estacionar a Opção B; (3) registar a Opção C como decisão futura; (4) tensões de identidade (E9/título) só com palavra expressa dele.
- **Estado:** AVALIAÇÃO ENTREGUE — nada implementado.

## 2026-12-04 — Opção A do parecer estrutural (camada de descoberta): APROVADA pelo proprietário; execução enfileirada para segunda-feira 7/dez (Agente 6)
- **Decisão do proprietário:** "Aprovo a Opção A (camada de descoberta)" — 4/dez/2026.
- **Âmbito aprovado (só camada de descoberta; sem alterações de conteúdo, sem reestruturação):** meta description, canonical, Open Graph e JSON-LD nas 6 páginas públicas; `robots.txt`; H1 nas páginas satélite; ligação das satélites ao menu/navegação do site (o que absorve a parte de ligação do item 2.3 da fila — `/novenas` órfã funcional).
- **Execução enfileirada:** sessão semanal do Agente 6 (Arquiteto Digital/Web/SEO), segunda-feira 7/dez/2026, com consolidação do Diretor-Geral — **na mesma sessão e no mesmo tema da correcção do favicon já atribuída** (entrada "Favicon invisível no Google", acima). Método da casa: implementação, verificação servida e relatório ao proprietário na conclusão.
- **Hoje (sexta-feira à noite):** nenhuma alteração ao site; a equipa retoma o trabalho na segunda-feira.
- **Continuam pendentes de decisão dele:** Opção B (preparar ou estacionar), Opção C (decisão estratégica futura) e as tensões de identidade (E9 — livro à entrada; título "Heróis").
- **Estado:** APROVADO — AGUARDA EXECUÇÃO segunda-feira 7/dez.

## 2026-12-04 — Ampliação da equipa: Agentes 7 (Marketing) e 8 (Crescimento) — CONSTITUÍDOS
- **Decisão do proprietário:** criar dois novos especialistas próprios nesta equipa — decisão estrutural, com autorização expressa dele, na sequência da conversa "Criar agentes especializados" (ChatGPT, troca final de 4/dez/2026): **Agente 7 — Diretor de Marketing e Estratégia de Conteúdo** e **Agente 8 — Especialista em Crescimento e Aquisição de Audiência**. A equipa passa de 7 para 9 agentes.
- **Definições (as da conversa, transcritas na carta):** o 7 define a estratégia de comunicação, torna o conteúdo interessante, atraente e partilhável, cria campanhas e séries de conteúdo, gere redes sociais e divulgação, mede o envolvimento e ajusta a estratégia — aplicado à casa: tornar a história da fé interessante e acessível; o 8 identifica públicos-alvo, desenvolve estratégias de aquisição, optimiza a conversão, analisa métricas e propõe melhorias, identifica parcerias e oportunidades — aplicado à casa: identificar audiências interessadas em história e fé e atrair novos leitores.
- **Fronteiras (palavras do proprietário):** podem propor campanhas, séries de conteúdo e estratégias de divulgação — **nada será publicado ou contratado sem a sua aprovação**; a atracção nunca se sobrepõe à credibilidade nem à régua da casa (Cristo e a Igreja; dúvida doutrinária = nenhuma proposta avança como publicável); sugerir ≠ implementar (Protocolo §12). Reportam através do Diretor-Geral — só ele reporta ao proprietário.
- **Escopo executado:** carta `EQUIPE.md` emendada (Agentes 7 e 8 com definições e fronteiras; estrutura passa a 9 agentes); esta decisão registada; nota no diário da equipa. **Sem alteração de frequências:** a cadência dos Agentes 7 e 8 fica como ponto em aberto, a definir com o ciclo semanal — nenhuma frequência foi inventada.
- **Estado:** CONSTITUÍDOS — cadência adoptada na entrada seguinte; aguarda a primeira atribuição.

## 2026-12-04 — Cadência dos Agentes 7 e 8: ADOPTADA tal e qual (proposta do ChatGPT)
- **Decisão do proprietário:** adoptar, sem alterações, a cadência proposta na conversa "Criar agentes especializados" (ChatGPT, 4/dez/2026) para os dois novos especialistas — resolve o ponto em aberto deixado na constituição dos Agentes 7 e 8.
- **Cadência adoptada:** monitorização diária (seg–sex: assuntos relevantes, acontecimentos, oportunidades editoriais e de divulgação, sinais de interesse do público — **nunca produzir só para encher calendário; trabalhar para resultados**) · planeamento semanal com ritmo seg/qua/sex partilhado com os agentes relevantes (seg: planeamento — assuntos, oportunidades e prioridades; qua: produção e avaliação — interessante, correcto e alinhado com a identidade do site e com a régua da casa; sex: relatório — resultados, oportunidades, propostas) · **Relatório mensal de Oportunidades, apresentado mesmo sem ser pedido** (oportunidades de crescimento identificadas; ideias de conteúdo e campanhas; problemas de comunicação encontrados; estratégias que vale a pena testar; resultados das iniciativas anteriores; recomendações prioritárias — quantidades como metas de referência, nunca obrigação de inventar) · revisão estratégica trimestral (qualidade, atractividade e coerência da comunicação; novas estratégias de alcance e expansão).
- **Indicadores do site:** visitantes e leitores recorrentes; tempo de leitura; páginas mais visitadas; pesquisas no Google; partilhas; crescimento das redes sociais. **Objectivo:** tornar A Linha da Fé uma referência em formação histórica, bíblica e católica.
- **Regra de autorização reafirmada:** os Agentes 7 e 8 podem propor campanhas, parcerias, anúncios e investimentos em divulgação — gastar, contratar, publicar campanhas ou falar oficialmente pelo site, só com a aprovação expressa do proprietário.
- **Integração (sem horários novos):** o ritmo semanal dobra-se no reporte existente da sessão de segunda-feira; o Relatório de Oportunidades entra no ciclo mensal (primeira segunda-feira) e a revisão estratégica no ciclo trimestral já previstos no job `linhadafe-equipa-segunda`.
- **Escopo executado:** carta `EQUIPE.md` emendada (nova subsecção "Cadência dos Agentes 7 e 8", substituindo a nota de ponto em aberto); esta decisão registada; nota no diário da equipa.
- **Estado:** CADÊNCIA EM VIGOR.

## 2026-12-04 — Opção A (camada de descoberta): ANTECIPADA pelo proprietário e EXECUTADA na mesma noite (Agente 6)
- **Decisão do proprietário:** "Vamos antecipar a opção A para já." — 4/dez/2026, ~18:40. A execução sai da sessão de segunda-feira 7/dez e faz-se de imediato, com a disciplina normal de revisão da equipa (implementação do Agente 6, revisão do Diretor-Geral sobre o diff antes do push).
- **Executado (commit `3c18e70`, push para main, deploy Vercel):**
  - **Home (`index.html`)** — tinha zero metadados de descoberta; ganha: meta description (redigida a partir das palavras do próprio hero), canonical `https://linhadafe.com/`, Open Graph completo (type/site_name/title/description/url/image — imagem: a pintura da Primeira Missa já existente em `assets/`, 1600×1182), Twitter Card (`summary_large_image`) e JSON-LD `WebSite` (validado por parse).
  - **Satélites (5)** — já tinham description e canonical; completadas com Open Graph/Twitter e JSON-LD `WebPage` derivados dos seus próprios title/description/canonical (sem texto novo inventado).
  - **`robots.txt`** — criado na raiz: `User-agent: *` · `Allow: /` · `Sitemap: https://linhadafe.com/sitemap.xml` (antes: 404).
  - **H1 nas 5 satélites** — o `<h2>` do cabeçalho de secção foi promovido a `<h1>`, com o selector CSS `.sec-head` alargado a `h1` — aparência visual idêntica, exactamente 1 H1 por página.
  - **Ligação ao menu/navegação (absorve a parte de ligação do item 2.3 da fila):** no menu da home, o grupo "Novenas" ganha o link «Novenas — página completa» → `/novenas` e o grupo "A Linha" ganha os links «página completa» → `/linha-do-tempo`, `/jesuitas-brasil`, `/d-sebastiao`, `/escravidao` (verificado que o router JS por hash não intercepta links sem `#` e que o fecho do menu é inócuo); a nav de topo das 4 páginas de história foi completada com o link `/novenas`, fechando o circuito entre satélites.
- **Fora do âmbito (respeitado):** nenhuma alteração de conteúdo; nenhuma reestruturação; a duplicação hub × satélites intocada (território da Fase 1/fonte única, item 1.1); `split.py` congelado — o repo é a fonte viva.
- **Verificação servida (linhadafe.com, download + grep, após deploy):** home — description ×1, canonical ×1, OG ×9, Twitter ×4, JSON-LD ×1, links «página completa» no menu ×5 (1 Novenas + 4 A Linha); cada satélite — OG ×9, JSON-LD ×1, H1 ×1; nav das 4 páginas de história com link `/novenas` presente; `robots.txt` HTTP 200 com o conteúdo exacto. Nota técnica: o domínio responde com redirect 308 de `linhadafe.com` para `www.linhadafe.com`; as verificações seguiram o redirect e confirmaram o conteúdo servido (os canonical mantêm a forma sem `www`, como já era convenção das satélites).
- **Consequência no calendário:** a sessão de segunda-feira 7/dez perde este item (ver também a entrada do favicon, seguinte).
- **Estado:** EXECUTADO E VERIFICADO NO AR. Itens 2.1 e 2.3 (parte de ligação) da fila consolidados como concluídos.

## 2026-12-04 — Favicon invisível no Google: EXTENSÃO DE ÂMBITO do proprietário e EXECUÇÃO na mesma corrida
- **Decisão do proprietário:** "Pode fazer o favicon junto." — 4/dez/2026, ~18:43. O item sai da sessão de segunda-feira 7/dez (onde estava atribuído desde a entrada "Favicon invisível no Google", acima) e junta-se à corrida da Opção A.
- **Diagnóstico (confirmado antes de executar):** a marca (cruz vermelha `#9e1b30` sobre quadrado branco arredondado) é idêntica em todo o lado — o SVG embutido na home é byte a byte igual a `assets/favicon.svg`; a home ligava os ícones só por URIs `data:` (que o Google ignora); as satélites ligavam a ficheiros reais mas sob `assets/`; na raiz, `/favicon.ico` devolvia 404 (via redirect).
- **Executado (commit `f6202d1`, push para main, deploy Vercel):** ficheiros reais gerados a partir da geometria da própria marca e publicados na **raiz** — `favicon.ico` (16/24/32/48), `favicon.svg` (a marca tal e qual), `favicon-16.png`, `favicon-32.png`, `favicon-48.png` (múltiplo de 48 para o Google), `favicon-192.png`, `favicon-512.png`, `apple-touch-icon.png` (180×180). Render verificado por cores dominantes contra o ícone original (branco + (158,27,48) nas mesmas proporções). As **6 páginas** apontam agora para os URLs reais da raiz, de forma consistente: a home substitui as 5 ligações `data:` e as satélites trocam `assets/` → raiz (5 linhas por página, nada mais). Os ficheiros antigos em `assets/` ficam no repo (não removidos; deixam de ser referenciados pelos `<head>`).
- **Verificação servida:** `GET /favicon.ico` → **200**, `image/vnd.microsoft.icon`, 4.514 bytes, com os tamanhos 16/24/32/48 dentro; `/favicon.svg` → 200 `image/svg+xml`; `/favicon-48.png` e `/apple-touch-icon.png` → 200 `image/png`; home servida com **0** ligações de ícone `data:` e referência a `/favicon.ico`; as 5 satélites servidas com referência a `/favicon.ico` na raiz.
- **Nota (fora do nosso controlo):** o Google só mostra o ícone novo nos resultados depois da próxima passagem do robô de indexação — dias, não imediato. Do lado do site, está tudo o que o Google pede.
- **Consequência no calendário:** a sessão semanal de segunda-feira 7/dez fica **só com o relatório semanal** (Agentes 5 + 6 + consolidação do 0) — Opção A e favicon, os dois itens técnicos que lá estavam, foram antecipados e concluídos hoje.
- **Estado:** EXECUTADO E VERIFICADO NO AR. Item 2.2 da fila consolidado como concluído.
