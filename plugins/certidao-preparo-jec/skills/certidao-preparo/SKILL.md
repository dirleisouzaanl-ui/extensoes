---
name: certidao-preparo
description: Lavra a certidão de tempestividade e preparo do Recurso Inominado (JEC Assis Chateaubriand/TJPR, PROJUDI) a partir do dossiê do processo (PDF ou texto colado), nos Modelos A, B ou C. Acionar quando o usuário colar ou anexar um dossiê com recurso inominado, ou pedir "certidão de preparo", "certifique o preparo", "tempestividade do recurso". Orquestra as skills linha-tempo-recursal, identifica-recorrente, prazo-juizado-tjpr e verifica-preparo, e entrega o texto só no chat.
---

# Certidão de preparo — entrada

Entrega **só o texto** da certidão no chat (nunca lança no PROJUDI). Uma certidão por recorrente.

## Como rodar

```bash
python3 -I scripts/certidao.py DOSSIE.pdf            # ou .txt com o texto colado
python3 -I scripts/certidao.py DOSSIE.txt --json     # tudo estruturado, para conferir etapa a etapa
```
Texto colado no chat: salve-o num .txt no scratchpad e passe o caminho.

Contagem: o plugin traz uma cópia da **prazo-juizado-tjpr** em `calendario/` (mesma regra e mesmo calendário do
TJPR, com 16/07, 20/08 e 18/12/2026). Se houver uma prazo-juizado-tjpr instalada, compatível e com calendário
mais completo, ela é usada. Para forçar uma: `--prazo CAMINHO/prazo.py`. Ao atualizar o calendário, atualize
também `calendario/references/feriados_tjpr.json`.

## Etapas (cada uma é uma skill e pode ser rodada sozinha)

| # | Skill | Saída que você confere |
|---|---|---|
| 1 | linha-tempo-recursal | sentença, embargos, decisão dos embargos (= ato-base), intimações do ato-base, recursos, guias |
| 2 | identifica-recorrente | a parte de cada recurso e a fonte (petição > advogado) |
| 3 | prazo-juizado-tjpr | intimação do recorrente → Começo → Dia 1 → Dia 10 |
| 4 | verifica-preparo | Modelo A/B/C, guia, data do pagamento, valor, 48 h |
| 5 | (este script) | texto do modelo de `references/modelos.md`, sem mudar nenhuma palavra fixa |

## Intimação do recorrente (etapa 3)

1. **Data de Leitura** na tabela da intimação do ato-base (inclui leitura automática). mov. seq. = a CONFIRMADA/LEITURA.
2. **Tabela não exportada** ("Erro ao adicionar documento"): ciência tácita = expedição + 10 dias corridos; se cair
   em dia não útil, o 1º dia útil seguinte (art. 5º, §§ 2º e 3º, Lei 11.419/06). Sempre vai para **CONFIRMAR**.
3. **Recorrente fora da intimação pelo portal**: DJEN (Tema 1.180/STJ) — publicação = 1º dia útil após a
   disponibilização; usa a linha "deu-se pela publicação… no DJEN".
4. Embargos julgados: conta da intimação da decisão dos embargos (art. 50). Embargos pendentes: não há contagem.

## Como entregar

1. Rode o script. Leia os blocos **CONFIRMAR ANTES DE ASSINAR** — são deduções. Se o usuário puder conferir
   (Data de Leitura no "+", recorrente), pergunte antes de dar a certidão por final.
2. Copie a certidão como saiu, sem reescrever. Não sobra colchete.
3. Liste os **pontos de atenção** em poucas linhas, os que mudam o resultado primeiro.
4. Se algo parecer errado, rode a etapa isolada (seção acima) para achar qual errou; não corrija o texto à mão
   sem dizer o que mudou e por quê.
5. Ao final, a skill **revisa-certidao-preparo** pode conferir o texto.

## Testes

`tests/run_tests.py PASTA_DOS_DOSSIES [--esperado GABARITO.json]` roda o pipeline nos dossiês e compara com o
gabarito (formato em `tests/esperado.exemplo.json`). Dossiês e gabarito real têm dados pessoais e ficam fora do
repositório, na máquina da Secretaria. Rodar depois de qualquer mudança nas regras.
