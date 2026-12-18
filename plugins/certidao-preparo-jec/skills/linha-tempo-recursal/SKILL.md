---
name: linha-tempo-recursal
description: Extrai do dossiê do PROJUDI (TJPR, Juizado Especial) os marcos do recurso inominado — sentença (HOMOLOGADA A DECISÃO DO JUIZ LEIGO ou JULGADA…), embargos de declaração e sua decisão, intimações do ato decisório com Data de Leitura, DJEN, recursos interpostos, guias e pagamentos — em JSON. Etapa 1 da certidao-preparo; serve também para qualquer análise que precise da linha do tempo do processo.
---

# Linha do tempo recursal

```bash
python3 -I scripts/linha_tempo.py DOSSIE.(pdf|txt) [--a-partir-do-mov N] [--leituras TABELA.txt]... [--todos]   # JSON em stdout
```

## Regras de classificação

- **Sentença**: o 1º ato de mérito — HOMOLOGADA A DECISÃO DO JUIZ LEIGO, JULGADA…, EXTINTO…, HOMOLOGADA A TRANSAÇÃO.
  "PROFERIDA DECISÃO POR JUIZ LEIGO" é só o projeto; "CONCLUSOS…" não é ato.
- **Embargos**: JUNTADA DE PETIÇÃO DE EMBARGOS DE DECLARAÇÃO **depois** da sentença (embargos anteriores, contra
  decisões interlocutórias, são ignorados).
- **Decisão dos embargos**: o 1º ato decisório depois do último embargo (HOMOLOGADA…, EMBARGOS… ACOLHIDOS/NÃO
  ACOLHIDOS/REJEITADOS, OUTRAS DECISÕES). Sem embargos, OUTRAS DECISÕES **não** substitui a sentença, mesmo que o
  recurso diga "Referente ao evento OUTRAS DECISÕES".
- **Ato-base** = decisão dos embargos, se houver; senão, a sentença.
- **Intimações do ato-base**: movimentos que citam o seq. do ato (`Referente ao evento (seq. N)`), mais os
  movimentos com "Erro ao adicionar documento" logo depois dele (seq. deduzido = anterior + 1, marcado `seq_deduzido`).
- **Tabela de intimações**: Nome, Prazo, Data de Leitura, Cumprimento, Decurso, Renúncia, Status/Leitor.
  Leitura também é lida do complemento ("Leitura automática em…", "Mandado lido(a) em…").
- **Tabela colada** (`--leituras`, pode repetir): a tabela do + da intimação copiada do PROJUDI, no formato do
  navegador (tabulações) ou do PDF (células quebradas). Cada linha é achada pelo nome da parte (ou por todas as
  palavras fortes dele) seguido de Prazo, Urgente, Pessoal, Online e das quatro datas; o Leitor termina no próximo
  polo ("Promovente/Promovido" ou "Polo Ativo/Passivo"), cabeçalho, rodapé, próxima movimentação ou nome de parte;
  na cópia da tela (com tabulações), no fim da linha. "(Leitura automática em…)" vai para `automatica`, e a "Data de
  veiculação no DJEN" da coluna Online, para `djen` (também na tabela exportada no PDF, onde antes podia ser lida como
  Data de Leitura). Se o texto trouxer várias tabelas, é dividido em cada "Referente ao evento (seq. N)".
  Vai para `marcos.leituras_coladas` (arquivo, linhas, `ref_seq`, `exp_seq`) só a tabela do ato-base; a de outro
  evento ou com leitura anterior ao ato fica de fora, com aviso em `marcos.avisos`.
- **Guias**: "Vinculação de Guia…" (nº, valor, PENDENTE/PAGO, quem vinculou) e "Informação de Pagamento…"
  (data do pagamento). Nos anexos do recurso: datas "DATA DO PAGAMENTO", nº de guias citados, pedido de AJG
  (só na peça N.1, com verbo de pedido — evita citações de sentenças anexadas).
- **Recursos**: além do texto, `aditamento` = a peça N.1 se apresenta como aditamento/ratificação de recurso já
  interposto.

## Dossiê parcial

Aceita dossiê que começa numa movimentação (gerado assim no PROJUDI ou com `--a-partir-do-mov N`). A saída traz
`recorte` (início, fim, parcial), `partes_fonte` e, em `marcos`, `sentenca_fora_do_dossie` e `avisos`.

- Sem a capa: o nº do processo vem do rodapé das páginas; as partes, das tabelas de intimação e do "DECORRIDO PRAZO DE…".
- Movimentos com "Erro ao adicionar documento" no início: seq. deduzido para trás a partir do próximo seq. conhecido.
- Embargos (ou "CONCLUSOS PARA SENTENÇA - EMBARGOS") antes do 1º ato de mérito: o dossiê começou depois da sentença;
  o ato vira decisão dos embargos e `sentenca` fica nula.
- 1º ato de mérito sem embargos antes: aviso para conferir se é mesmo a sentença; se a petição do recurso relatar
  embargos já opostos/julgados, aviso **Atenção** com o trecho (indício; não muda a classificação).

## Limites

- O dossiê traz só a **data** dos movimentos, não a hora.
- Comprovantes em imagem não têm texto: a data do pagamento vem do PROJUDI ou fica para conferir.
- PDF: usa `pdftotext -raw` (pacote poppler-utils); as quebras de página (\f) e o espaço duro são removidos antes da
  leitura. Se a extração sair vazia (PDF digitalizado), peça o texto colado.
- Anexos do recurso: guias citadas (nº com ou sem zeros à esquerda), datas de pagamento ("pago em", "pagamento
  realizado em") e CPF/CNPJ citados (`cpf_cnpj_citados`), usados pelas etapas 2 e 4.
