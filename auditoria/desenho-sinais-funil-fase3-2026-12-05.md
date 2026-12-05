# DESENHO — Fase 3 da medição: sinais anônimos do funil e da perseverança (item 4.6)
## Equipa Permanente A Linha da Fé · 5 de dezembro de 2026 · **DESENHO APENAS — sem código**
### Decisão-base: Alternativa C aprovada pelo proprietário (5/dez/2026, ~11:36). Parecer: `auditoria/parecer-medicao-frutos-2026-12-05.md`.

---

## 1. Dependência (sequenciamento obrigatório)
A implementação desta fase está **sequenciada para depois da fase piloto da migração de fonte única** (item 1.1 — piloto com `d-sebastiao.html` concluído e verificado). Razão: o script do Curso («O Caminho») existe hoje **duplicado** dentro de `index.html`; instrumentar agora é fazer o trabalho duas vezes e colidir com a migração. Até lá: desenho congelado, nenhum código. A dependência está registada no item 4.6 da fila consolidada.

## 2. Princípios do desenho (não negociáveis — do parecer §4)
- **Anônimo e agregado:** só contadores somados por dia. Sem cookies, sem impressão digital, sem identificadores de aparelho ou de pessoa, sem endereços guardados.
- **Nomenclatura honesta (04):** os sinais contam **aparelhos/navegadores** e **percursos**, nunca «pessoas» nem «conversões». Quem usa dois aparelhos conta duas vezes; quem limpa o navegador «recomeça». O painel apresenta tendências e a **forma da curva**, não placares.
- **Emissão só em transições de estado:** o sinal nasce quando o estado local muda pela primeira vez (o `localStorage` já é a fonte da verdade local) — nunca em cada visita ou clique repetido.
- **Falha silenciosa:** se o envio falhar (sem rede, endpoint em baixo), o site e o progresso local não são afectados em nada. Medir nunca pode partir a experiência de quem reza/estuda.

## 3. Sinais (eventos)
### 3.1 Funil do Curso «O Caminho» (o coração do pedido)
| Sinal | Momento de emissão (transição local) | Leitura no painel |
|---|---|---|
| `curso_inicio` | Primeira lição marcada como concluída (de 0 para ≥1) | Aparelhos que começaram |
| `curso_modulo` (com `modulo` = 1..8) | Última lição pendente de um módulo é concluída | Conclusão por módulo → **curva de abandono** |
| `curso_concluido` | 43.ª lição concluída (43/43) | Percursos concluídos |
### 3.2 Vida de oração servida
| Sinal | Momento | Leitura |
|---|---|---|
| `novena_dia` (com `novena` = id, `dia` = 1..9) | Leitor marca/abre um dia de novena acompanhando a época | Quantos aparelhos acompanham dia após dia (perseverança na novena) |
| `terco_roteiro` | Roteiro do Terço aberto até ao fim de uma sequência de mistérios | Uso real do roteiro de oração |
### 3.3 Perseverança na Palavra
| Sinal | Momento | Leitura |
|---|---|---|
| `nt_capitulo` (agregado por dia, sem detalhe de livro/capítulo) | Capítulo do NT marcado como lido | Ritmo de leitura sustentada |
| `nt_concluido` | 260.º capítulo marcado | Percursos de leitura completos |
### 3.4 Descoberta
| Sinal | Momento | Leitura |
|---|---|---|
| `agenda_clique` (com `destino` = id da festa/novena) | Clique num item da agenda «A acontecer» | A agenda (v1) cumpre o seu fim: levar à festa/novena a tempo |

## 4. Transporte e armazenamento (a decidir na implementação, nesta ordem de preferência)
1. **Eventos personalizados do próprio Vercel Web Analytics** (`window.va('event', …)`), se o plano activo os suportar sem custo — zero infraestrutura nova; os sinais vivem ao lado das visitas. *(Verificar na implementação: eventos personalizados podem exigir plano pago — se exigirem, cai-se para a opção 2 sem drama; não se paga nada sem palavra do proprietário, Nível 3.)*
2. **Endpoint mínimo da casa** (função serverless, família da `api/contato.js`) que só **incrementa contadores por dia** numa store de chave-valor mínima. Nota: provisionar armazenamento é ato na conta do proprietário (como a ativação da Fase 1) — preparar-lhe o passo-a-passo na altura.
- Carga útil de cada sinal: `{ sinal, dia (AAAA-MM-DD), parâmetros discretos do quadro }` — nada mais viaja.
- Retenção: contadores diários agregados, sem prazo de expiração necessário (não há dados pessoais para expirar).

## 5. Painel «Sinais do caminho» (interno — relatório semanal)
Secção fixa do relatório semanal do Diretor-Geral, com a nota fixa do parecer e a moldura de 1 Cor 3,6:
- Chegada (do Vercel Analytics + Search Console): visitantes únicos/semana, origens, páginas de entrada, pesquisas que nos encontram.
- Funil do Curso: começaram → por módulo → concluíram; destaque para o **módulo com maior abandono** (é aí que a equipa trabalha a seguir).
- Perseverança: regressos, leitura do NT, novenas acompanhadas, uso do Terço, cliques da agenda.
- Fruto qualitativo: mensagens do formulário de contato citadas sem nomes, quando existirem.
- Linguagem vigiada pelo 04: tendências e curva, nunca placar; «passos», nunca «conversões».

## 6. Critérios de aceitação da futura implementação (para a corrida própria)
Sinais emitidos uma única vez por transição (teste com aparelho limpo e com progresso prévio); zero cookies novos (verificado no navegador); falha do endpoint sem qualquer efeito visível; contadores conferidos contra um percurso de teste completo (43 lições em ambiente de teste); verificação servida; antes/depois registados no diário.

---
*Desenho registado a 5/dez/2026. Implementação: corrida própria, depois da fase piloto da migração de fonte única (item 1.1). Nenhum código escrito nesta corrida.*
