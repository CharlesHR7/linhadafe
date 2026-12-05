# PACOTE DE EXECUÇÃO — Agenda “A acontecer — próximos dias” (versão 1)
## Equipa A Linha da Fé · Etapa C · Diretor-Geral (Agente 0), com Agentes 4 e 6

**Data:** 5 de dezembro de 2026
**Autorização:** decisão do proprietário, 5/dez/2026, ~10:06 — Alternativa B do parecer `parecer-agenda-acontecer-home-2026-12-05.md` APROVADA **incluindo a execução da versão 1** no âmbito recomendado.
**Âmbito:** só a home (`index.html`). Sem replicação pelas satélites. Sem URLs novas. Sem imagens. Sem rotação.

## Especificação de construção (a do parecer, sem desvios)

1. **Bloco** `<section id="agenda">` dentro do hero, **depois da introdução e antes da figura do hero e do carrossel**; título H2 “A acontecer — próximos dias”; começa `hidden` e só se revela se houver itens (bloco vazio nunca mostra enchimento nem datas velhas); sem JavaScript, uma frase honesta remete para o Calendário e para Datas.
2. **Modelo híbrido:**
   - **Base litúrgica reutilizada:** o script do Calendário cristão expõe `window.LDF_FESTAS = festasDoDia` (a sua própria função, que já junta `FIXAS` + datas móveis calculadas da Páscoa). A agenda **não** copia a tabela de festas — consome a mesma fonte. Entram solenidades, festas, a Comemoração dos Fiéis Defuntos, o Tríduo e a Quarta-feira de Cinzas; memórias, datas da família e costumes locais ficam de fora (critério de relevância/acção do parecer).
   - **Sobreposição editorial datada** (`AGENDA_EDITORIAL`, no próprio script da agenda): registos com id, título, tipo, início, fim, `mostrarDesde`, destino, fonte e ciclo/ano confirmado. Campanhas **não rolam** para o ano seguinte sem reconfirmação da fonte.
3. **Regras de exibição:** janela rolante de 14 dias; festas/solenidades visíveis até 7 dias antes; itens a decorrer durante todo o intervalo; máximo de **5 itens**; ordenação: (1) a decorrer, (2) por proximidade do início, (3) em igualdade, solenidade/festa antes de campanha/casa. Saída automática às 24h do último dia (fuso local do visitante, como o calendário).
4. **Registos editoriais da v1 (fontes confirmadas):**
   - Oração de Santo André — 30/nov–24/dez/2026, destino `/novenas#novena-santo-andre` (página da casa, publicada 5/dez).
   - Novena de Natal — 16–24/dez/2026, anunciada desde 2/dez, destino `/novenas#novena-natal`.
   - Coleta Nacional para a Evangelização (CNBB, Campanha 2026) — 12–13/dez/2026, confirmada na CNBB (cnbb.org.br, artigo da Campanha 2026: “será realizada nos dias 12 e 13 de dezembro”); destino: o artigo da CNBB.
5. **Aceitação (a do parecer):** a 5/dez mostra os 5 itens do exemplo com rótulos e destinos correctos; a 9/dez a Imaculada já saiu; a 17/dez a Novena de Natal aparece “a decorrer”; a 25/dez os itens de dezembro já saíram; nenhuma segunda cópia do calendário; telemóvel legível sem carrossel nem deslocamento horizontal; todos os destinos existem.

## Revisão dupla (regra da casa)
- **Agente 4 (Editor-Chefe):** datas, títulos, rótulos, destinos e fontes do diff — pode rejeitar.
- **Agente 6 (Arquiteto Digital):** partilha da lógica do calendário sem duplicação, acessibilidade, comportamento sem JS, ausência de impacto no carrossel/calendário/santo do dia.
- Só depois das duas aprovações: commit, push e verificação servida (download + grep de linhadafe.com).

## Manutenção (assumida pela equipa)
- **Mensal (~20–30 min, sessão de segunda-feira do Agente 6 com consolidação do 0):** rever os próximos 45–60 dias, confirmar destinos e preparar/validar os registos editoriais do período seguinte.
- **Por época (1–2 h):** Advento/Natal, Quaresma/Semana Santa/Páscoa — reconfirmar campanhas na fonte institucional antes de as registar (regra: sem reconfirmação, a campanha não entra).
- **Sem edição diária:** entrada, ordenação e saída são calculadas das datas.
