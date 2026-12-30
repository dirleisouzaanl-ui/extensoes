---
name: modelos-gesprijud-jec
description: Indica e explica os modelos padronizados do GESPRIJUD/TJPR para o Juizado Especial Cível e o Juizado Especial da Fazenda Pública (233 modelos de código CC.NNN, como 02.208, 07.214, 02.271.001 ou 10.273, chancelados pela Corregedoria e disponíveis no PROJUDI) — qual usar em cada ato, o que o texto diz, prazo, fundamento legal, quem assina, variáveis e a sequência entre os modelos (termo → ofício → intimação; cálculo → impugnação → OPV ou precatório). Acionar sempre que o usuário citar GESPRIJUD, "modelo padronizado", "modelo padrão", "modelo da Corregedoria" ou um código no formato 00.000, e também ao conferir, auditar, redigir ou adaptar carta, mandado, carta precatória, ofício, termo, certidão ou requisição de pequeno valor (OPV/RPV) dos Juizados Cível e da Fazenda Pública segundo o padrão institucional, inclusive em correição ou ao criar modelo próprio. Para os modelos próprios da vara (código numérico de seis dígitos), a skill é modelos-documentos-projudi.
---

# Modelos GESPRIJUD — Juizados Especiais Cível e da Fazenda Pública

Base formada pela leitura integral dos arquivos de dois quadros do GESPRIJUD, colhidos em
30/12/2026 de <https://gesprijud.tjpr.jus.br/quadros-de-modelos-projudi-juizados>:

- **Juizado Especial Cível (JEC)** — 189 arquivos: 180 modelos numerados (faixa 200–269),
  8 templates de categoria e 1 declaração de residência.
- **Juizado Especial da Fazenda Pública (JEFP)** — 61 arquivos: 53 modelos numerados (faixa
  270–299), 4 templates e 4 anexos de atendimento. O JEFP usa ainda 87 modelos da faixa 200.

## Onde está cada coisa

- `references/guia.md` — Juizado Cível; ler antes de responder. Seção 2: tabela de decisão por
  ato (carta × precatória × mandado). Seção 3: fluxos encadeados. Seção 4: prazos e advertências.
  Seção 5: estrutura, quem assina, variáveis do PROJUDI e campos preenchidos à mão. Seção 6:
  pontos de atenção encontrados nos arquivos.
- `references/guia-jefp.md` — Fazenda Pública; ler quando o réu ou executado for ente público ou
  o assunto for OPV, RPV ou precatório. Seção 1: quais modelos do Cível a Fazenda aproveita.
  Seção 2: tabela de decisão. Seção 3: fluxo do cumprimento de sentença contra o ente. Seções 4
  a 6: prazos, particularidades e pontos de atenção. Pressupõe o `guia.md` para o que é comum.
- `references/catalogo.md` e `references/catalogo-jefp.md` — lista completa por categoria, com a
  disponibilidade em JEC, JEFP e JECrim e a assinatura de cada modelo.
- `references/modelos/` (Cível) e `references/modelos-jefp/` (Fazenda Pública) — texto integral,
  um arquivo por categoria. Os de precatória e de mandado do Cível passam de 180 KB; em vez de
  abri-los inteiros, usar o script, que procura nas duas competências:

```bash
python3 scripts/modelo.py 07.214                  # texto integral e link do arquivo
python3 scripts/modelo.py 09.235 08.213 02.226    # vários de uma vez
python3 scripts/modelo.py --busca "rosto dos autos"   # modelos que contêm a expressão
python3 scripts/modelo.py --lista 10              # títulos de uma categoria, com a competência
```

Sem execução de código, procurar o cabeçalho `## 07.214` no arquivo da categoria e ler só aquela seção.

## Como escolher o modelo

1. Identificar a competência pelo polo passivo: ente público, autarquia ou empresa pública →
   Fazenda Pública, começando por `guia-jefp.md`; particulares → Cível. Na Fazenda, o modelo
   próprio (faixa 270) prevalece; só na falta dele vale o modelo da faixa 200 marcado para o JEFP.
   Depois, identificar o ato e a fase do processo: conhecimento, cumprimento de sentença ou
   execução de título extrajudicial. Há pares de modelos quase iguais em que a fase muda a consequência — no
   cumprimento de sentença intima-se da penhora com 15 dias úteis para impugnar; na execução
   extrajudicial o executado é remetido à audiência pós-penhora, onde oferece embargos.
2. Definir o meio: carta postal (01 citação, 02 intimação), mandado (07) ou carta precatória (04,
   que o quadro descreve como "para outros Estados").
3. Localizar o código na tabela de decisão do guia. Precatória e mandado têm o mesmo número para
   o mesmo ato (04.2NN ↔ 07.2NN); a partir de `.225` a carta de intimação também coincide.
4. Conferir o destinatário — reclamante, reclamado, testemunha; pessoa física ou jurídica —,
   porque as advertências mudam de um para outro.
5. Preferir o modelo específico; os genéricos (02.200, 04.220, 07.220, 08.200) servem quando não
   existe específico.
6. Abrir o texto do modelo antes de afirmar prazo, fundamento ou redação. Os modelos se parecem
   muito e a memória troca um pelo outro com facilidade; o texto está a um comando de distância.
7. Verificar na seção 3 do guia se o ato pertence a um fluxo e indicar o que vem antes e depois
   (por exemplo, penhora no rosto dos autos: termo 09.235 → ofício 08.213 → intimação 02.226; na
   Fazenda, cálculo 02.270.003 → impugnação 02.271.001 → OPV 10.273).
8. Verificar na seção 6 do guia correspondente se há ponto de atenção para o modelo indicado e avisar.

## Formato da resposta

Direto, no padrão de ordenação de cumprimento:

> Ordenar **Mandado**, com modelo **07.214 — MANDADO - INTIMAÇÃO - Cumprimento de Sentença -
> RECLAMADO**. Prazo: 15 dias úteis do recebimento para pagar; multa de 10%. Assina o servidor,
> por ordem do juiz. Preencher à mão: nada além do cálculo anexo.

Depois da linha principal, só o que for útil: campos a preencher à mão, modelos seguintes do fluxo
e alerta de ponto de atenção. Ao explicar o conteúdo, citar o trecho literal entre aspas, com o
código. O GESPRIJUD sugere escrever o nome do modelo no campo "Orientações/Observações" ao ordenar
o cumprimento — lembrar disso quando o usuário estiver ordenando.

## Conferir um documento ou modelo próprio contra o padrão

Quando o pedido for auditar um expediente já emitido ou um modelo da vara, comparar com o modelo
GESPRIJUD correspondente e entregar uma tabela "ponto × o que o padrão traz × o que o documento
traz × correção". Olhar, nesta ordem: ato e destinatário corretos; prazo (dias úteis, contados do
recebimento, Enunciado 13 do Fonaje); advertências e fundamento legal; quem assina; variáveis e
campos deixados sem preencher (`XXX`, `[inserir]`); blocos "MUDOU DE ENDEREÇO?" e "POSSUI
DÚVIDAS?" nas comunicações às partes. Diferença de redação que não altera prazo, consequência ou
assinatura é adaptação local legítima — apontar sem tratar como erro.

## Convivência com a lista de modelos da vara

A skill `modelos-documentos-projudi` cobre os modelos próprios da vara, de código numérico de
seis dígitos. Esta cobre o padrão institucional, de código `CC.NNN`, que a Corregedoria recomenda
adotar e que já está no PROJUDI com o mesmo nome. Se a pergunta for apenas "qual modelo uso" e as
duas estiverem disponíveis, responder pela que o usuário nomear; sem indicação, dar o modelo da
vara e, na mesma resposta, o código GESPRIJUD equivalente.

## Limites

- A base cobre o **Juizado Especial Cível** (faixa 200–269) e o **Juizado Especial da Fazenda
  Pública** (270–299). O Juizado Criminal (300+) está na mesma página do site, mas não nesta
  base: dizer isso, sem improvisar um código.
- Nenhum dos dois quadros traz alvará, edital, ofício precatório, ato ordinatório nem despacho,
  decisão ou sentença. Requisição de pequeno valor (OPV) só existe no quadro da Fazenda Pública.
- Os modelos de OPV dão a forma do documento e os prazos que ele anuncia; não substituem a
  conferência de teto, cálculo e retenções, nem os sistemas próprios de RPV e de precatório.
- Os arquivos do site são de consulta; a versão vigente é a do modelo de mesmo nome no PROJUDI.
  Os pontos de atenção da seção 6 vêm desses arquivos — conferir no PROJUDI antes de afirmar que persistem.
- Coleta de 30/12/2026. Código não encontrado pode ser modelo novo, "Modelo indisponível"
  (04.206, 07.206, 08.231, 08.233) ou de outra competência.
- Concluir, assinar e expedir são atos do usuário. Não alterar, criar nem remover modelos no PROJUDI.
