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
