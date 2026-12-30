# Modelos GESPRIJUD — Juizado Especial Cível (TJPR)

Base de conhecimento montada a partir da leitura integral dos modelos de documentos
padronizados do **Juizado Especial Cível** publicados pelo GESPRIJUD (Programa de Gestão
Priorizada no 1º Grau de Jurisdição, chancelados pela Corregedoria-Geral da Justiça do TJPR).

- **Fonte:** <https://gesprijud.tjpr.jus.br/quadros-de-modelos-projudi-juizados> — quadro "Juizado Especial Cível"
  (caminho no site: GESPRIJUD › Modelos de Documentos › Modelos Juizados Especiais).
- **Coleta:** 30/12/2026. A página indicava "modificado há 11 meses"; as certidões 13.203 a 13.207
  trazem a marca "Atualizado em 16/10/2026".
- **Volume lido:** 189 arquivos — 180 modelos numerados, 8 *templates* de categoria e 1 declaração de residência.
  Quatro códigos constam como "Modelo indisponível" (04.206, 07.206, 08.231, 08.233).
- **Conteúdo desta pasta:** este guia (análise + catálogo com link de cada arquivo) e, em
  [`modelos/`](modelos/), o texto integral de todos os modelos, um arquivo por categoria.

> **Aviso do próprio GESPRIJUD:** os arquivos do site servem só para consulta e conhecimento prévio.
> A expedição deve ser feita com o modelo de mesmo nome **dentro do PROJUDI**, que é a versão
> mantida e atualizada. Use esta base para *escolher* o modelo e *saber o que ele diz*; não para
> copiar o texto no lugar do modelo do sistema.

Base normativa do uso dos modelos: arts. 171 e 172 do Código de Normas do Foro Judicial (CNFJ) e
Ofício-Circular nº 275/2021/CGJ. O GESPRIJUD sugere que, ao ordenar o cumprimento, o nome do
modelo a utilizar seja escrito no campo "Orientações/Observações".

---

## 1. Como a numeração funciona

O código é `CC.NNN` ou `CC.NNN.SSS`:

- `CC` = categoria do documento (ver tabela abaixo);
- `NNN` = faixa da competência: **200–269 Juizado Especial Cível**, 270–299 Juizado Especial da
  Fazenda Pública, 300+ Juizado Especial Criminal;
- `.SSS` = variação do mesmo modelo (ex.: 02.202.001 reclamado, 02.202.002 testemunha).

| Cat. | Documento | Tipo de cumprimento no PROJUDI | Tipo de documento | Modelos |
|---|---|---|---|---|
| 01 | Carta de Citação | Citação (via postal) | Citação | 7 + template |
| 02 | Carta de Intimação | Intimação (via postal) | Intimação | 27 + template |
| 04 | Carta Precatória | Carta Precatória (PARA OUTROS ESTADOS) | Carta Precatória | 40 + template |
| 06 | Adjudicação | Auto de Adjudicação, Carta de Adjudicação | Carta de Adjudicação | 2 |
| 07 | Mandado | Mandado | Mandado | 40 + template |
| 08 | Ofício | Ofício | Ofício | 20 + template |
| 09 | Termos | Termo, Termo de Caução, de Compromisso, de Levantamento de Penhora, de Penhora | Termo | 14 + template |
| 13 | Certidão | Certidão, de Crédito Judicial, de Dívida, de Honorários, Explicativa | Certidão | 22 + template |
| 14 | Comunicação em Carta Precatória | — | Cumprimento | 4 + template |
| 15 | Requerimentos | — | Requerimento Diligências | 2 |
| 16 | Pedido Inicial (não disponível no PROJUDI) | — | — | 2 + declaração de residência |

**Regra prática de espelhamento:** carta precatória (04) e mandado (07) têm **o mesmo número para o
mesmo ato** (04.2NN ↔ 07.2NN, de 200 a 236) e praticamente o mesmo texto; muda só o invólucro
(deprecante/deprecado × "MANDA ao Oficial") e a assinatura. A partir de `.225` a carta de
intimação (02) também usa o mesmo número (02.225 ↔ 04.225 ↔ 07.225 etc.).

---

## 2. Qual modelo usar — tabela de decisão por ato

| Ato / situação | Carta (postal) | Precatória | Mandado |
|---|---|---|---|
| Citação + audiência de conciliação — reclamado pessoa física | 01.200 | 04.204 | 07.204 |
| Citação + audiência de conciliação — reclamado pessoa jurídica | 01.201 | 04.205 | 07.205 |
| Citação + audiência UNA — reclamado | 01.205 | 04.236 | 07.236 |
| Citação — execução de título extrajudicial | 01.202 | 04.203 | 07.203 |
| Citação — IDPJ | 01.203 | 04.202 | 07.202 |
| Citação + contrarrazões (petição inicial indeferida) | 01.204 | 04.235 | 07.235 |
| Citação — cumprimento de sentença penal, arbitral ou estrangeira | 01.206 | — | — |
| Intimação genérica | 02.200 | 04.220 | 07.220 |
| Intimação de audiência (conciliação ou AIJ) — reclamante | 02.201 | 04.207 | 07.207 |
| Intimação de audiência de conciliação — reclamado já citado, PF / PJ | 02.244 / 02.245 | — | — |
| Intimação de AIJ — reclamado | 02.202.001 | 04.208.001 | 07.208.001 |
| Intimação de AIJ — testemunha | 02.202.002 | 04.208.002 | 07.208.002 |
| Condução coercitiva de testemunha | — | 04.231 | 07.231 |
| Custas por não comparecimento em audiência — reclamante | 02.203 | 04.209 | 07.209 |
| Decisão liminar | 02.204 | 04.210 | 07.210 |
| Sentença — reclamante | 02.205 | 04.212 | 07.212 |
| Sentença — reclamado | 02.206 | 04.211 | 07.211 |
| Sentença de extinção com custas (art. 51) — reclamante | 02.232 | 04.232 | 07.232 |
| Sentença de homologação de acordo | 02.233 | 04.233 | 07.233 |
| Contrarrazões ao recurso inominado | 02.234 | 04.234 | 07.234 |
| Impugnação à contestação | 02.230 | 04.230 | 07.230 |
| Regularizar representação — reclamante / reclamado | 02.210 / 02.211 | 04.216 / 04.217 | 07.216 / 07.217 |
| Dar prosseguimento — reclamante | 02.212 | 04.218 | 07.218 |
| Alvará ou saque — reclamante informa como quer receber | 02.213 | — | — |
| Cumprimento de sentença — reclamante diz se quer executar | 02.207 | 04.213 | 07.213 |
| Cumprimento de sentença — reclamado paga em 15 dias | 02.208 | 04.214 | 07.214 |
| Execução extrajudicial — audiência pós-penhora (art. 53) | 02.209.001 | 04.215.001 | 07.215.001 |
| Execução extrajudicial — bloqueio SISBAJUD + audiência pós-penhora | 02.209.002 | 04.215.002 | 07.215.002 |
| Cumprimento de sentença — bloqueio SISBAJUD | 02.225 | 04.225 | 07.225 |
| Cumprimento de sentença — penhora no rosto dos autos | 02.226 | 04.226 | 07.226 |
| Cumprimento de sentença — penhora de imóvel por termo | 02.227 | 04.227 (+ avaliação) | 07.227 (+ avaliação) |
| Cumprimento de sentença — penhora de veículo por termo | 02.228 | 04.228 (+ avaliação e depósito) | 07.228 (+ avaliação e depósito) |
| Penhora, avaliação e intimação — cumprimento de sentença, veículo RENAJUD | — | 04.221 | 07.221 |
| Penhora e avaliação — execução extrajudicial, veículo RENAJUD | — | 04.222 | 07.222 |
| Penhora, avaliação e intimação — cumprimento de sentença, bens genéricos / imóvel | — | 04.223.001 / .002 | 07.223.001 / .002 |
| Penhora e avaliação — execução extrajudicial, bens genéricos / imóvel | — | 04.224.001 / .002 | 07.224.001 / .002 |
| Remoção, avaliação e depósito de veículo penhorado | — | 04.229 | 07.229 |
| Remoção de bens (depósito com o exequente) | — | 04.201 | 07.201 |
| Constatação / averiguação | — | 04.200 | 07.200 |
| Leilão — datas do 1º e 2º leilão | 02.214 | 04.219 | 07.219 |

Diferença que decide entre os pares "cumprimento de sentença" × "execução de título extrajudicial":
no cumprimento de sentença o modelo já manda **intimar da penhora e do prazo de impugnação**
(15 dias úteis, art. 525, § 11, CPC); na execução extrajudicial o modelo adverte que, feita a
penhora, o executado será chamado para **audiência de conciliação, onde oferece embargos**
(art. 53, § 1º, Lei 9.099/1995) — por isso "PENHORA e AVALIAÇÃO", sem "INTIMAÇÃO".

---

## 3. Fluxos em que os modelos se encadeiam

**Penhora no rosto dos autos — juízo que decretou a penhora:**
termo `09.235` (penhora sobre crédito do executado em outro processo) → ofício ao outro juízo
`08.213` (assinado pelo juiz; anexar decisão e cálculo atualizado) → intimação do executado
`02.226` / `04.226` / `07.226` (art. 860 CPC; impugnação em 15 dias úteis).

**Penhora no rosto dos autos — juízo que recebe o pedido:**
termo `09.215` (penhora decretada por outro juízo sobre crédito destes autos) → ofício de resposta
`08.214` (informa a anotação e anexa a comprovação). Leilão em outro juízo com reserva de valor: `08.215`.

**Bloqueio SISBAJUD positivo:**
cumprimento de sentença → `02.225` / `04.225` / `07.225` (5 dias úteis para alegar
impenhorabilidade ou excesso, art. 854, §§ 2º e 3º; sem manifestação, converte em penhora sem
termo — Enunciado 140 Fonaje; depois, impugnação em 15 dias úteis).
Execução extrajudicial → `02.209.002` / `04.215.002` / `07.215.002` (mesmos 5 dias + audiência do art. 53).
Ativo bloqueado não precificado ou sem comando de venda → ofício à instituição `08.226`.

**Veículo (RENAJUD):**
arresto `09.216` (ou `09.218` se alienado fiduciariamente) → penhora por termo `09.217` (ou
`09.219`, penhora de direitos; avaliação pela tabela FIPE, art. 871, IV, CPC) → intimação
`02.228` / `07.228` → ofício ao credor fiduciário `08.225` (30 dias para informar o crédito) →
remoção ao pátio do leiloeiro `07.229` → leilão `02.214` → levantamento `09.220`.

**Imóvel:**
certidão para averbação premonitória `13.221` (art. 828 CPC) → penhora por termo `09.221`
(executado como depositário) → intimação `02.227` ou `07.227` (com avaliação e intimação do
cônjuge, art. 842 CPC) → auto de adjudicação `06.207` → carta de adjudicação/alienação/arrematação
`06.206` → levantamento `09.222`.

**Recurso inominado:**
certidão de tempestividade e preparo `13.217` (ou `13.218`, com pedido de justiça gratuita) →
intimação para contrarrazões `02.234` (10 dias úteis, por advogado) → Turma Recursal.

**Carta precatória:**
como deprecante — expedição `04.xxx`; cobrança por decurso de prazo `14.203` (ou ofício `08.234`
se a CP é física); pedido de devolução `14.201`.
Como deprecado — comunica audiência designada `14.200`; presta informações `14.202`; devolução
com o motivo `08.243`.

**Pauta de audiências:**
suspeita de prevenção `13.210` → retirada de pauta `13.211`; citação negativa `13.212`; declínio
de competência `13.213`; ordem do magistrado `13.214`; redesignação por suspensão de expediente
`13.215`; instruções de audiência virtual à parte com advogado `13.219`.

**Comunicação pessoal fora do correio/oficial:**
em secretaria `13.202`; e-mail `13.204` (positiva) / `13.203` (negativa); WhatsApp `13.206` /
`13.205`; telefone `13.207` (só positiva).

**Valores e contas judiciais:**
como o credor quer receber `02.213`; caução `09.210`; transferência do depósito a outro juízo
`08.216`; correção do cadastro da conta `08.217.000`; conta migrada do Banco do Brasil
`08.217.001`; pedido a outro juízo para alterar a titularidade da conta `08.212`.

---

## 4. Prazos e advertências que os modelos fixam

Regra geral de contagem nos modelos: **dias úteis, a contar do recebimento** da comunicação
(Enunciado 13 do Fonaje).

| Situação | Prazo no modelo | Consequência / fundamento citado |
|---|---|---|
| Execução de título extrajudicial — pagar | 3 dias úteis | Parcelamento em até 6x com 30% de entrada (art. 916 CPC); sem pagamento, penhora; após penhora, audiência com embargos (art. 53, § 1º, Lei 9.099) |
| Cumprimento de sentença — pagar | 15 dias úteis | Multa de 10% sobre o valor atualizado; penhora; impugnação em 15 dias úteis após o prazo de pagamento, sem nova intimação (art. 52 Lei 9.099 c/c art. 525 CPC). O modelo fala só em multa, não em honorários |
| Cumprimento de sentença — reclamante dizer se executa | 15 dias úteis | Arquivamento |
| IDPJ — manifestação | 15 dias úteis | Art. 135 CPC |
| Recurso contra sentença | 10 dias úteis | Por advogado e com preparo, salvo gratuidade (arts. 41 e 42 Lei 9.099; Lei 18.413/2014) |
| Contrarrazões | 10 dias úteis | Advogado obrigatório (art. 41, § 2º); com ou sem resposta, segue à Turma Recursal |
| Impugnação à contestação | 15 dias úteis | Sem manifestação o processo segue |
| Regularizar representação | 15 dias úteis | Até 20 salários mínimos segue sem advogado; acima: extinção para o reclamante (art. 76, § 1º, I, CPC) ou revelia para o reclamado (art. 76, § 1º, II, CPC; art. 20 Lei 9.099) |
| Dar prosseguimento | 5 dias úteis | Extinção (art. 485, § 1º, CPC) |
| Alvará ou saque — escolher forma de recebimento | 5 dias úteis | Dados exigidos: banco, conta, agência, operação (só CEF), titular, CPF/CNPJ |
| SISBAJUD — impenhorabilidade ou excesso | 5 dias úteis | Art. 854, §§ 2º e 3º, CPC; conversão em penhora sem termo (Enunciado 140 Fonaje) |
| Impugnação à penhora | 15 dias úteis | Art. 525, § 11, CPC |
| Custas por ausência em audiência | Vencimento da guia anexa | Protesto e inscrição em SPC/Serasa |
| Extinção do art. 51 — custas | 15 dias após notificação pós-trânsito | Art. 25 da IN TJPR nº 01/2015 |
| Protesto (ofício ao tabelionato) | 3 dias úteis para cumprir | Sustação, cancelamento ou restabelecimento |
| Audiência una — pedir intimação de testemunhas | Até 5 dias antes | Art. 34, § 1º, Lei 9.099; contestação escrita ou oral na própria audiência; advogado obrigatório acima de 20 SM (art. 9º) |
| Averbação premonitória — comunicar ao juízo | 10 dias da averbação | Art. 828, § 1º, CPC |
| Mandado parado há mais de 15 dias | Devolução em 24 horas | Art. 294 CNFJ (certidão 13.209) |
| Autos com juiz leigo em atraso | Devolução em 10 dias | Certidão 13.208 |
| Comunicação eletrônica sem resposta | 24 h + reiteração por mais 24 h | Certidões negativas 13.203 / 13.205 |

Advertências padronizadas sobre audiência:

- **Reclamado ausente** (conciliação ou AIJ): julgamento tomando por verdadeiros os fatos do
  reclamante (arts. 18, § 1º, e 20 da Lei 9.099).
- **Reclamante ausente:** arquivamento e cobrança de custas (Lei 18.413/2014).
- **Pessoa jurídica:** preposto com carta de preposição e poderes para transigir, sem necessidade
  de vínculo empregatício (art. 9º, § 4º); possível inversão do ônus da prova em relação de consumo
  (art. 6º, VIII, CDC).
- **Conciliação:** advogado não é necessário (Enunciado 36 Fonaje).
- **Testemunha ausente:** despesas do adiamento (art. 455, § 5º, CPC), condução coercitiva, multa
  e crime de desobediência.
- **Executado na penhora:** embaraçar a penhora é ato atentatório à dignidade da justiça, multa
  de até 20% (art. 774 CPC); bens essenciais à habitabilidade ficam de fora (Enunciado 14 Fonaje).

---

## 5. Anatomia dos modelos

**Cabeçalho comum a quase todos:** `$formatacaoModeloPadrao` → `$cabecalho` →
`$dadosProcessoCompletoSemContato` (três ofícios usam `$dadosProcessoSemValorSemData`: 08.225,
08.226, 08.243).

**Cartas (01 e 02):** título → prazo → "Destinatário(a)" → "Por meio desta carta, fica:
1. CITADO(A)/INTIMADO(A)… 2. ADVERTIDO(A)…" → blocos "MUDOU DE ENDEREÇO?" (art. 19, § 2º,
Lei 9.099) e "POSSUI DÚVIDAS?" (atendimento das 12h às 18h, balcão virtual, WhatsApp) →
assinatura → "OBSERVAÇÃO" sobre consulta por chave de validação → quando há audiência, quadro
"INSTRUÇÕES PARA PARTICIPAÇÃO DE AUDIÊNCIA NA MODALIDADE VIRTUAL" (Microsoft Teams, chave, link e
QR Code).

**Cartas precatórias (04):** urgência → prioridades da parte → ORIGEM → DEPRECANTE → DEPRECADO
(preencher cidade/estado à mão) → "Referente ao(à)…" → observação com `$chaveAcessoProcesso` →
"OBJETO: PROCEDER à: 1. CITAÇÃO/INTIMAÇÃO… 2. ADVERTÊNCIA…" → solicitação de contatos eletrônicos
(telefone, WhatsApp, e-mail) → instrução ao oficial para perguntar por outros endereços →
assinatura do juiz → número do cumprimento e prazo.
Havendo audiência virtual, o oficial deve **indagar se a parte tem estrutura técnica** e marcar
"PODERÁ PARTICIPAR DA AUDIÊNCIA VIRTUAL: ( ) SIM ( ) NÃO"; se não tiver, a secretaria deprecada
orienta sobre sala equipada.

**Mandados (07):** tipo e natureza do cumprimento → urgência → prioridades → número/prazo → tipo
do mandado → "O(A) Juiz(a) de Direito …, referente ao(à) … MANDA ao(à) Sr(a). Oficial(a) de
Justiça que proceda à: …" → mesmos itens da precatória → blocos de endereço e dúvidas → assinatura.
Os mandados de citação e intimação trazem a linha **"cumprimento preferencial por meio
eletrônico"**; não a trazem os de constatação, remoção, penhora, avaliação e condução (07.200,
07.201, 07.221 a 07.224, 07.227 a 07.229, 07.231).

**Ofícios (08):** destinatário → meio de envio → número do cumprimento → vocativo → "Atendendo ao
contido nos autos supracitados, solicito…" → "Atenciosamente" → assinatura → observação pedindo
resposta por meio eletrônico, mensageiro ou malote digital.

**Termos (09):** "No dia `$data.getDataPorExtenso()`, nesta Secretaria do `$vara.getDescricao()`…
em cumprimento ao determinado pelo(a) Juiz(a)… lavrei o presente TERMO DE …" → dados do bem →
"Eu, `$logon.getNome()`, `$logon.getGrupo().getDescricao()`, digitei e conferi." → assinatura.

**Certidões (13):** título → "Certifico que…" → **"Era o que tinha a certificar."** → assinatura do
servidor. Não há local e data no fecho (só a 13.201 usa `$localDataPorExtenso`).

### Quem assina

| Variável | Quem assina | Onde aparece |
|---|---|---|
| `$assinaturaUsuarioLogadoPorOrdemJuiz2` | Servidor, por ordem do juiz | Cartas (01, 02), mandados (07), termos (09), maioria dos ofícios |
| `$assinaturaJuizDireito2` | Juiz(a) | Todas as cartas precatórias (04), carta e auto de adjudicação (06), ofícios 08.212, 08.213, 08.216, 08.217.000, 08.228 e 08.230.001 |
| `$assinaturaUsuarioLogado2` | Servidor, em nome próprio | Certidões (13) e comunicações em carta precatória (14) |

Oferecem as duas assinaturas ("OU"): 09.202 (oficial ad hoc) e 13.201 (honorários de dativo).
O ofício 08.243 registra "Assinatura autorizada pelo Decreto Judiciário nº 753/2011".
No título, o sufixo **"(Juiz)"** indica ofício assinado pelo magistrado.

### Variáveis do PROJUDI mais usadas

- **Processo:** `$numeroUnicoFormatado`, `$autos.getNumeroUnicoFormatado()`,
  `$!autos.getClasseProcessual().getDescricao()`, `$!autos.getAssuntoPrincipal().getDescricao()`,
  `$dataAutuacao`, `$valorAcao`, `$processoCivelValorAcao`, `$autosDataTransitoJulgado`,
  `$chaveAcessoProcesso`.
- **Juízo:** `$vara.getDescricao()`, `$vara.getCidade()`, `$juizo.getDescricao()`, `$comarca`,
  `$!autos.getJuizResponsavel().getNome()`.
- **Partes:** `$partesPoloAtivo`, `$partesPoloPassivo`, `$partesAtivasDocumentos`,
  `$partesPassivasDocumentos`, `$partePoloPassivoCompleto`, `$sugestaoPartesProcessoAtiva`.
- **Parte selecionada na expedição:** `$parteSelecionadaDadosBasicos`, `$parteSelecionadaNome`,
  `$parteSelecionadaDocumentos`, `$parteSelecionadaDadosCompletos`,
  `$parteSelecionadaDadosNascimento`, `$parteSelecionadaCPF`, `$parteSelecionadaEmail`,
  `$parteSelecionadaTelefone`, `$!parteSelecionada.tipoParteProcesso.descricao`,
  `$!parteSelecionadaPrioridades`.
- **Audiência:** `$audienciaTipo`, `$audienciaDataHora`, `$audienciaModalidade`, `$audienciaChave`,
  `$audienciaLink`, `$audienciaQRCode`, `$qrCodeAudienciaConciliacaoJEC`, `$audienciasProcesso`.
- **Cumprimento e mandado:** `$cumprimentoNumero`, `$cumprimentoCartorio.getDescrevePrazo()`,
  `$citacao.getDescrevePrazo()`, `$intimacao.getDescrevePrazo()`,
  `$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()`,
  `$cumprimentoCartorio.getNaturezaMandado().getDescricao()`, `$mandadoUrgenteFormatado`,
  `$!mandado.getTipoUrgenciaMandado().getDescricao()`,
  `$!mandado.getTipoMandadoOficialJustica().getDescricao()`.
- **Usuário e data:** `$logon.getNome()`, `$logon.getGrupo().getDescricao()`,
  `$data.getDataPorExtenso()`, `$localDataPorExtenso`.
- **Advogados e sentença (certidão de honorários):** `$descricoesAdvogadosParteComNomeParte`,
  `$parteSentenciadaDataPublicacaoSentenca`.

### O que sempre é preenchido à mão

Marcadores `XXX`, `[inserir]`, `(inserir …)`, `[***escolher…***]`:

- conteúdo da decisão, prazo e consequência nos modelos genéricos e de liminar (02.200, 02.204, 04.210, 04.220, 07.210, 07.220);
- cidade/estado do juízo deprecado em todas as precatórias;
- dados do veículo (Renavam, marca/modelo, placa, ano, cor e, se alienado, credor fiduciário);
- matrícula e serviço de registro do imóvel;
- número, vara, comarca e valor do processo alheio na penhora no rosto dos autos;
- datas do 1º e 2º leilão;
- conta judicial, agência e valores nos ofícios à CEF e nos termos de caução;
- movimento e datas nas certidões (início e fim do prazo recursal, valor do preparo).

Modelos de **múltipla escolha** (apagar as opções não usadas): 08.210 protesto (sustação /
cancelamento / restabelecimento), 08.232 INSS (sete pedidos: histórico de consignado, suspensão de
desconto, penhora de benefício, pensão alimentícia, representante legal, inexistência de
dependentes, outras informações — para o que o PREVJUD não entrega), 08.243 devolução de CP (sete
motivos), 13.202 e 13.204/13.206/13.207 (conteúdo da intimação), 13.203/13.205 (cinco motivos da
negativa).

---

## 6. Pontos de atenção encontrados nos arquivos de consulta

São imperfeições dos arquivos .docx publicados; conferir no modelo do PROJUDI antes de assumir
que persistem.

| Modelo | Observação |
|---|---|
| 02.208 | Cita "Lei nº 9.099/**1955**"; o par 04.214 traz 1995 |
| 02.211 | Prazo de "15 (quinze) dias" sem "úteis"; o 02.210 diz "dias úteis" |
| 02.206 | Prazo recursal sem a referência ao Enunciado 13 Fonaje, presente no 02.205 |
| 02.233 | `formatacaoModeloPadrao` sem o `$` — sairia como texto no documento |
| 02.245 | Itens numerados 3.1 a 3.5 sob o título "2. ADVERTIDO(A)" |
| 01.203 | "no prazo de prazo de 15 (quinze) dias úteis" |
| 01.202 | Linha de prazo usa `$intimacao.getDescrevePrazo()`; as demais citações usam `$citacao…` |
| 02.212, 04.218, 07.218 | "o processo poderá será extinto" |
| 04.200 | Aspas curvas na condição da urgência (`!= ““`), diferente dos demais |
| 04.224.002 | "àt Secretaria" |
| 07.224.002 | Cita art. 836, **§ 2º**, CPC onde os demais citam o § 1º |
| 06.206 | "Juiz(a) de Direito do `$!autos.getJuizResponsavel().getNome()`, da `$vara…`" — nome do juiz repetido no lugar do juízo |
| 08.213 | Variável quebrada: `$partesPolo tivo` |
| 08.216, 08.217.000 | Endereçados ao Gerente da CEF, mas com vocativo "Senhor(a) Juiz(a)" |
| 08.230.001 | Requisição de testemunha em modelo cível fundamentada no art. 221, § 3º, do CPP |
| 13.205 | Negativa por WhatsApp, opção (iii), fala em "endereço de e-mail" |
| 13.207 | Contato por telefone descrito como "CITAÇÃO / INTIMAÇÃO / NOTIFICAÇÃO ELETRÔNICA" |
| 13.211 | Começa por "Ante o exposto acima" — pressupõe a 13.210 logo antes |
| 13.221 × 13.222 | Textos idênticos; a versão "Processo de Conhecimento" também fala em "parte exequente" |
| 02.202.001 | O arquivo baixado chama-se "02.202 … TESTEMUNHA", mas o conteúdo é o do reclamado |

---

## 7. Catálogo completo com link de cada arquivo

Colunas JEC / JEFP / JECrim: competências em que o modelo está disponível no PROJUDI, conforme o
quadro. "Assinatura" foi apurada pela variável de assinatura presente no texto.

### 01. Carta de Citação

- **Tipo de cumprimento (PROJUDI):** Citação (via postal)
- **Tipo de documento:** Citação
- **Texto integral:** [modelos/01-carta-de-citacao.md](modelos/01-carta-de-citacao.md)

| Código | Modelo | JEC | JEFP | JECrim | Assinatura | Obs. |
|---|---|:-:|:-:|:-:|---|---|
| TEMPLATE | [TEMPLATE - CARTA - CITAÇÃO - JECÍVEL](https://gesprijud.tjpr.jus.br/documents/52127994/69894909/TEMPLATE+-+CARTA+-+CITA%C3%87%C3%83O+-+JEC%C3%8DVEL.docx/eff7e756-f957-7b6c-8536-ec7f0b4277d7) |  |  |  | Servidor por ordem |  |
| 01.200 | [CARTA - CITAÇÃO e INTIMAÇÃO - Audiência Conciliação - RECLAMADO P. FÍSICA](https://gesprijud.tjpr.jus.br/documents/52127994/69894909/01.200+CARTA+-+CITA%C3%87%C3%83O+e+INTIMA%C3%87%C3%83O+-+Audi%C3%AAncia+-+RECLAMADO+P.+F%C3%8DSICA.docx/f5d1c014-afc4-a2a0-9f41-6eeb74458f4a) | ✔ |  |  | Servidor por ordem |  |
| 01.201 | [CARTA - CITAÇÃO e INTIMAÇÃO - Audiência Conciliação - RECLAMADO P. JURÍDICA](https://gesprijud.tjpr.jus.br/documents/52127994/69894909/01.201+CARTA+-+CITA%C3%87%C3%83O+e+INTIMA%C3%87%C3%83O+-+Audi%C3%AAncia+-+RECLAMADO+P.+JUR%C3%8DDICA.docx/f38ab35f-f1cf-60ae-e4fc-dbd365594cdf) | ✔ |  |  | Servidor por ordem |  |
| 01.202 | [CARTA - CITAÇÃO e INTIMAÇÃO - Execução de Título Extrajudicial](https://gesprijud.tjpr.jus.br/documents/52127994/69894909/01.202+CARTA+-+CITA%C3%87%C3%83O+e+INTIMA%C3%87%C3%83O+-+Execu%C3%A7%C3%A3o+de+t%C3%ADtulo+extrajudicial.docx/82aa568d-f6da-4fb7-5478-78cceb0f64d5) | ✔ |  |  | Servidor por ordem |  |
| 01.203 | [CARTA - CITAÇÃO e INTIMAÇÃO - IDPJ](https://gesprijud.tjpr.jus.br/documents/52127994/69894909/01.203+CARTA+-+CITA%C3%87%C3%83O+e+INTIMA%C3%87%C3%83O+-+IDPJ/ee530ea6-54a0-0f04-a1f3-97a04648a795) | ✔ |  |  | Servidor por ordem |  |
| 01.204 | [CARTA - CITAÇÃO e INTIMAÇÃO - Contrarrazões - Petição inicial indeferida](https://gesprijud.tjpr.jus.br/documents/52127994/69894909/01.204+CARTA+-+CITA%C3%87%C3%83O+e+INTIMA%C3%87%C3%83O+-+Contrarraz%C3%B5es+-+Peti%C3%A7%C3%A3o+inicial+indeferida/4bcbf674-970f-c0a8-9ed7-d18915585f06) | ✔ |  |  | Servidor por ordem |  |
| 01.205 | [CARTA - CITAÇÃO e INTIMAÇÃO - Audiência UNA - RECLAMADO](https://gesprijud.tjpr.jus.br/documents/d/gesprijud/01-205-carta-citacao-e-intimacao-audiencia-una-reclamado) | ✔ | ✔ |  | Servidor por ordem |  |
| 01.206 | [CARTA - CITAÇÃO e INTIMAÇÃO - Cumprimento de Sentença (Sentença penal, arbitral ou estrangeira)](https://gesprijud.tjpr.jus.br/documents/d/gesprijud/01-206-carta-citacao-e-intimacao-cumprimento-de-sentenca-sentenca-penal-arbitral-ou-estrangeira-) | ✔ |  |  | Servidor por ordem | Novo |

### 02. Carta de Intimação

- **Tipo de cumprimento (PROJUDI):** Intimação (via postal)
- **Tipo de documento:** Intimação
- **Texto integral:** [modelos/02-carta-de-intimacao.md](modelos/02-carta-de-intimacao.md)

| Código | Modelo | JEC | JEFP | JECrim | Assinatura | Obs. |
|---|---|:-:|:-:|:-:|---|---|
| TEMPLATE | [TEMPLATE - CARTA - INTIMAÇÃO - JECÍVEL](https://gesprijud.tjpr.jus.br/documents/52127994/69894917/TEMPLATE+-+CARTA+-+INTIMA%C3%87%C3%83O+-+JEC%C3%8DVEL.docx/41b25fd9-4bdf-8e35-9453-ed02266d37bc) |  |  |  | Servidor por ordem |  |
| 02.200 | [CARTA - INTIMAÇÃO - Genérica](https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.200+CARTA+-+INTIMA%C3%87%C3%83O+-+Gen%C3%A9rica.docx/60e6639f-ed35-68f2-946c-4e284d7d9526) | ✔ | ✔ |  | Servidor por ordem |  |
| 02.201 | [CARTA - INTIMAÇÃO - Audiência Conciliação ou AIJ - RECLAMANTE](https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.201+CARTA+-+INTIMA%C3%87%C3%83O+-+Audi%C3%AAncia+-+RECLAMANTE.docx/0a3093a5-e8da-7a7f-dc5a-6b7efe2bd88f) | ✔ | ✔ |  | Servidor por ordem |  |
| 02.202.001 | [CARTA - INTIMAÇÃO - Audiência de Instrução e Julgamento - RECLAMADO](https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.202+CARTA+-+INTIMA%C3%87%C3%83O+-+Audi%C3%AAncia+-+TESTEMUNHA.docx/23e0c7fc-8a12-cbc9-c752-760ba5caa990) | ✔ |  |  | Servidor por ordem |  |
| 02.202.002 | [CARTA - INTIMAÇÃO - Audiência de Instrução e Julgamento - TESTEMUNHA](https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.202.002+CARTA+-+INTIMA%C3%87%C3%83O+-+Audi%C3%AAncia+de+Instru%C3%A7%C3%A3o+e+Julgamento+-+TESTEMUNHA/2b316f84-48f9-163d-0d84-6574634df485) | ✔ | ✔ |  | Servidor por ordem |  |
| 02.203 | [CARTA - INTIMAÇÃO - Custas não comparecimento em audiência - RECLAMANTE](https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.203+CARTA+-+INTIMA%C3%87%C3%83O+-+Custas+n%C3%A3o+comparecimento+em+audi%C3%AAncia+-+RECLAMANTE.docx/589a281e-3c72-ff9c-23a3-06b069e80bd1) | ✔ | ✔ |  | Servidor por ordem |  |
| 02.204 | [CARTA - INTIMAÇÃO - Decisão Liminar](https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.204+CARTA+-+INTIMA%C3%87%C3%83O+-+Decis%C3%A3o+Liminar.docx/6298fbf0-a8c8-b3c8-dac1-d6e5c0c04890) | ✔ | ✔ |  | Servidor por ordem |  |
| 02.205 | [CARTA - INTIMAÇÃO - Sentença - RECLAMANTE](https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.205+CARTA+-+INTIMA%C3%87%C3%83O+-+Senten%C3%A7a+-+RECLAMANTE.docx/9a944af6-adaf-59e5-70ca-32a22141f00b) | ✔ |  |  | Servidor por ordem |  |
| 02.206 | [CARTA - INTIMAÇÃO - Sentença - RECLAMADO](https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.206+CARTA+-+INTIMA%C3%87%C3%83O+-+Senten%C3%A7a+-+RECLAMADO.docx/da55ce96-d504-6106-c46e-d24d41bc1d4f) | ✔ | ✔ |  | Servidor por ordem |  |
| 02.207 | [CARTA - INTIMAÇÃO - Cumprimento de Sentença - RECLAMANTE](https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.207+CARTA+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+RECLAMANTE.docx/a2404fbb-0a1d-24ec-45ed-0f167aa0bc3c) | ✔ |  |  | Servidor por ordem |  |
| 02.208 | [CARTA - INTIMAÇÃO - Cumprimento de Sentença - RECLAMADO](https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.208+CARTA+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+RECLAMADO.docx/d84210c7-b5bc-438f-0eca-01c41b9b25f0) | ✔ |  |  | Servidor por ordem |  |
| 02.209.001 | [CARTA - INTIMAÇÃO - Execução de Titulo Extrajudicial - Audiência Pós Penhora - EXECUTADO](https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.209.001+CARTA+-+INTIMA%C3%87%C3%83O+-+Execu%C3%A7%C3%A3o+de+Titulo+Extrajudicial+-+Audi%C3%AAncia+P%C3%B3s+Penhora+-+EXECUTADO/ec6b22a0-8d4e-912a-1ca3-297694b77111) | ✔ |  |  | Servidor por ordem |  |
| 02.209.002 | [CARTA - INTIMAÇÃO - Execução de Título Extrajudicial - SISBAJUD - Audiência Pós Penhora - EXECUTADO](https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.209.002+CARTA+-+INTIMA%C3%87%C3%83O+-+Execu%C3%A7%C3%A3o+de+T%C3%ADtulo+Extrajudicial+-+SISBAJUD+-+Audi%C3%AAncia+P%C3%B3s+Penhora+-+EXECUTADO/e9bffa58-8627-02cc-a535-15863abfc84e) | ✔ |  |  | Servidor por ordem |  |
| 02.210 | [CARTA - INTIMAÇÃO - Regularizar Representação - RECLAMANTE](https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.210+CARTA+-+INTIMA%C3%87%C3%83O+-+Regularizar+Representa%C3%A7%C3%A3o+-+RECLAMANTE.docx/2daf4212-be47-3ca6-51a7-f399f9d49b63) | ✔ | ✔ |  | Servidor por ordem |  |
| 02.211 | [CARTA - INTIMAÇÃO - Regularizar Representação - RECLAMADO](https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.211+CARTA+-+INTIMA%C3%87%C3%83O+-+Regularizar+Representa%C3%A7%C3%A3o+-+RECLAMADO.docx/44229bf3-bd45-b6d8-935f-f03236501785) | ✔ | ✔ |  | Servidor por ordem |  |
| 02.212 | [CARTA - INTIMAÇÃO - Prosseguimento - RECLAMANTE](https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.212+CARTA+-+INTIMA%C3%87%C3%83O+-+Prosseguimento+-+RECLAMANTE.docx/137b3c30-4309-8f3a-c4ce-386826f739e1) | ✔ | ✔ |  | Servidor por ordem |  |
| 02.213 | [CARTA - INTIMAÇÃO - Alvará ou Saque - RECLAMANTE](https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.213+CARTA+-+INTIMA%C3%87%C3%83O+-+Alvar%C3%A1+ou+Saque+-+RECLAMANTE.docx/1c0273bf-70c5-3a70-688a-db338239b90d) | ✔ | ✔ |  | Servidor por ordem |  |
| 02.214 | [CARTA - INTIMAÇÃO - Leilão](https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.214+CARTA+-+INTIMA%C3%87%C3%83O+-+Leil%C3%A3o+-+EXEQUENTE.docx/c85024c1-665d-c712-ddbb-b245b67bbd8a) | ✔ |  |  | Servidor por ordem |  |
| 02.225 | [CARTA - INTIMAÇÃO - Cumprimento de Sentença - Bloqueio SISBAJUD](https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.225+CARTA+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+Bloqueio+SISBAJUD.docx/d286f328-16ea-3616-57f6-499b00070c24) | ✔ |  |  | Servidor por ordem |  |
| 02.226 | [CARTA - INTIMAÇÃO - Cumprimento de Sentença - Penhora no Rosto dos Autos](https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.226+CARTA+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+Penhora+no+Rosto+dos+Autos.docx/35bb76ac-4e35-1b61-bd14-d2810a63e284) | ✔ |  |  | Servidor por ordem |  |
| 02.227 | [CARTA - INTIMAÇÃO - Cumprimento de Sentença - Penhora de Bem Imóvel por termo](https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.227+CARTA+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+Penhora+de+Bem+Im%C3%B3vel+por+termo.docx/10a7ba32-114f-7424-6b9c-e1e6e90921b8) | ✔ |  |  | Servidor por ordem |  |
| 02.228 | [CARTA - INTIMAÇÃO - Cumprimento de Sentença - Penhora de Veículo por termo](https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.228+CARTA+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+Penhora+de+Ve%C3%ADculo+por+termo.docx/77368181-c745-9dd6-8a9a-1d7d7f22bb0a) | ✔ |  |  | Servidor por ordem |  |
| 02.230 | [CARTA - INTIMAÇÃO - Impugnação à Contestação](https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.230+CARTA+-+INTIMA%C3%87%C3%83O+-+Impugna%C3%A7%C3%A3o+%C3%A0+Contesta%C3%A7%C3%A3o.docx/57ca0434-705a-f5c9-9cbf-12103073db16) | ✔ | ✔ |  | Servidor por ordem |  |
| 02.232 | [CARTA - INTIMAÇÃO - Sentença de Extinção - Condenação em Custas (art. 51) - RECLAMANTE](https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.232+CARTA+-+INTIMA%C3%87%C3%83O+-+Senten%C3%A7a+de+Extin%C3%A7%C3%A3o+-+Condena%C3%A7%C3%A3o+em+Custas+%28art.+51%29+-+RECLAMANTE.docx/ea9b6642-058a-469e-792d-5e58418d9e05) | ✔ | ✔ |  | Servidor por ordem |  |
| 02.233 | [CARTA - INTIMAÇÃO - Sentença de Homologação](https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.233+CARTA+-+INTIMA%C3%87%C3%83O+-+Senten%C3%A7a+de+Homologa%C3%A7%C3%A3o.docx/cbd262e6-feb4-2b2b-4789-af641012e001) | ✔ | ✔ |  | Servidor por ordem |  |
| 02.234 | [CARTA - INTIMAÇÃO - Contrarrazões - Recurso Inominado](https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.234+CARTA+-+INTIMA%C3%87%C3%83O+-+Contrarraz%C3%B5es+-+Recurso+Inominado.docx/f61597d4-eadd-8479-bb07-58bb36154fa9) | ✔ | ✔ |  | Servidor por ordem |  |
| 02.244 | [CARTA - INTIMAÇÃO - Audiência Conciliação - RECLAMADO P. FÍSICA](https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.244+CARTA+-+INTIMA%C3%87%C3%83O+-+Audi%C3%AAncia+Concilia%C3%A7%C3%A3o+-+RECLAMADO+P.+F%C3%8DSICA.docx/051e2cf5-94be-0aec-88ea-2476516a5ef1) | ✔ |  |  | Servidor por ordem |  |
| 02.245 | [CARTA - INTIMAÇÃO - Audiência Conciliação - RECLAMADO P. JURÍDICA](https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.245+CARTA+-+INTIMA%C3%87%C3%83O+-+Audi%C3%AAncia+Concilia%C3%A7%C3%A3o+-+RECLAMADO+P.+JUR%C3%8DDICA.docx/20671f0a-6c5a-4da4-ff80-0772e3d33b5b) | ✔ |  |  | Servidor por ordem |  |

### 04. Carta Precatória

- **Tipo de cumprimento (PROJUDI):** Carta Precatória (PARA OUTROS ESTADOS)
- **Tipo de documento:** Carta Precatória
- **Texto integral:** [modelos/04-carta-precatoria.md](modelos/04-carta-precatoria.md)

| Código | Modelo | JEC | JEFP | JECrim | Assinatura | Obs. |
|---|---|:-:|:-:|:-:|---|---|
| TEMPLATE | [TEMPLATE - CARTA PRECATÓRIA - JECÍVEL](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/TEMPLATE+-+CARTA+PRECAT%C3%93RIA.docx/a6a4df23-7f91-0ee7-3653-e6d314488105) |  |  |  | Juiz(a) |  |
| 04.200 | [CARTA PRECATÓRIA - Constatação](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.200+CARTA+PRECAT%C3%93RIA+-+Constata%C3%A7%C3%A3o.docx/57c239ed-adf8-d96f-603e-42f0eb530888) | ✔ |  |  | Juiz(a) |  |
| 04.201 | [CARTA PRECATÓRIA - Remoção](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.201+CARTA+PRECAT%C3%93RIA+-+Remo%C3%A7%C3%A3o.docx/9dbb3b98-a1fa-afc6-a0bc-5f0828264c84) | ✔ |  |  | Juiz(a) |  |
| 04.202 | [CARTA PRECATÓRIA - CITAÇÃO - IDPJ](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.202+CARTA+PRECAT%C3%93RIA+-+CITA%C3%87%C3%83O+-+IDPJ.docx/949dcd75-1e9a-3974-f287-03fcc865b6fe) | ✔ |  |  | Juiz(a) |  |
| 04.203 | [CARTA PRECATÓRIA - CITAÇÃO - Execução de título extrajudicial](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.203+CARTA+PRECAT%C3%93RIA+-+CITA%C3%87%C3%83O+-+Execu%C3%A7%C3%A3o+de+t%C3%ADtulo+extrajudicial.docx/692cdcdf-05e3-7e8b-b90c-0de2ccf86a7a) | ✔ |  |  | Juiz(a) |  |
| 04.204 | [CARTA PRECATÓRIA - CITAÇÃO e INTIMAÇÃO - Audiência Conciliação - RECLAMADO P. FÍSICA](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.204+CARTA+PRECAT%C3%93RIA+-+CITA%C3%87%C3%83O+e+INTIMA%C3%87%C3%83O+-+Audi%C3%AAncia+-+RECLAMADO+P.+F%C3%8DSICA.docx/b9d922ed-648c-1018-114d-199b2f146c30) | ✔ |  |  | Juiz(a) |  |
| 04.205 | [CARTA PRECATÓRIA - CITAÇÃO e INTIMAÇÃO - Audiência Conciliação - RECLAMADO P. JURÍDICA](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.205+CARTA+PRECAT%C3%93RIA+-+CITA%C3%87%C3%83O+e+INTIMA%C3%87%C3%83O+-+Audi%C3%AAncia+-+RECLAMADO+P.+JUR%C3%8DDICA.docx/5dc0837e-2b13-230a-d1bb-857c6d933990) | ✔ |  |  | Juiz(a) |  |
| 04.206 | Modelo indisponível | | | | — | sem arquivo |
| 04.207 | [CARTA PRECATÓRIA - INTIMAÇÃO - Audiência Conciliação ou AIJ - RECLAMANTE](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.207+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Audi%C3%AAncia+-+RECLAMANTE.docx/e889bc94-f540-cccb-4d7f-6fb247d55b71) | ✔ | ✔ |  | Juiz(a) |  |
| 04.208.001 | [CARTA PRECATÓRIA - INTIMAÇÃO - Audiência de Instrução e Julgamento - RECLAMADO](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.208+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Audi%C3%AAncia+-+TESTEMUNHA.docx/1203ece3-e3de-98b7-3b86-c382c917a041) | ✔ |  |  | Juiz(a) |  |
| 04.208.002 | [CARTA PRECATÓRIA - INTIMAÇÃO - Audiência de Instrução e Julgamento - TESTEMUNHA](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.208.002+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Audi%C3%AAncia+de+Instru%C3%A7%C3%A3o+e+Julgamento+-+TESTEMUNHA.docx/d18de6ba-09c9-999c-9304-03fba7056da3) | ✔ | ✔ |  | Juiz(a) |  |
| 04.209 | [CARTA PRECATÓRIA - INTIMAÇÃO - Custas não comparecimento em audiência - RECLAMANTE](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.209+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Custas+n%C3%A3o+comparecimento+em+audi%C3%AAncia+-+RECLAMANTE.docx/a608b88e-e58c-fbc2-b154-79e2114dd3ec) | ✔ | ✔ |  | Juiz(a) |  |
| 04.210 | [CARTA PRECATÓRIA - INTIMAÇÃO - Decisão Liminar](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.210+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Decis%C3%A3o+Liminar.docx/c2c1ff9a-3e0a-a902-d1df-c9fc9ba77629) | ✔ | ✔ |  | Juiz(a) |  |
| 04.211 | [CARTA PRECATÓRIA - INTIMAÇÃO - Sentença - RECLAMADO](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.211+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Senten%C3%A7a+-+RECLAMADO.docx/59e43bd5-1888-38bc-041a-4253c234098c) | ✔ | ✔ |  | Juiz(a) |  |
| 04.212 | [CARTA PRECATÓRIA - INTIMAÇÃO - Sentença - RECLAMANTE](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.212+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Senten%C3%A7a+-+RECLAMANTE.docx/91a96bd9-35e6-242d-29bf-39f1a8844b97) | ✔ |  |  | Juiz(a) |  |
| 04.213 | [CARTA PRECATÓRIA - INTIMAÇÃO - Cumprimento de Sentença - RECLAMANTE](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.213+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+RECLAMANTE.docx/4d18b041-275c-fb98-a910-6280089edb3d) | ✔ |  |  | Juiz(a) |  |
| 04.214 | [CARTA PRECATÓRIA - INTIMAÇÃO - Cumprimento de Sentença - RECLAMADO](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.214+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+RECLAMADO.docx/068e8719-41d9-a20e-a485-13fca51f5201) | ✔ |  |  | Juiz(a) |  |
| 04.215.001 | [CARTA PRECATÓRIA - INTIMAÇÃO - Execução de Título Extrajudicial - Audiência Pós Penhora - EXECUTADO](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.215.001+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Execu%C3%A7%C3%A3o+de+T%C3%ADtulo+Extrajudicial+-+Audi%C3%AAncia+P%C3%B3s+Penhora+-+EXECUTADO/488f8e5a-6bc4-9710-aa76-35d7e3dccc61) | ✔ |  |  | Juiz(a) |  |
| 04.215.002 | [CARTA PRECATÓRIA - INTIMAÇÃO - Execução de Título Extrajudicial - SISBAJUD - Audiência Pós Penhora - EXECUTADO](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.215.002+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Execu%C3%A7%C3%A3o+de+T%C3%ADtulo+Extrajudicial+-+SISBAJUD+-+Audi%C3%AAncia+P%C3%B3s+Penhora+-+EXECUTADO.docx/022c63a6-e3c6-dd62-160e-a7f1ff7d197e) | ✔ |  |  | Juiz(a) |  |
| 04.216 | [CARTA PRECATÓRIA - INTIMAÇÃO - Regularizar Representação - RECLAMANTE](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.216+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Regularizar+Representa%C3%A7%C3%A3o+-+RECLAMANTE.docx/c1520f56-7db1-884a-534c-57b75f12828d) | ✔ | ✔ |  | Juiz(a) |  |
| 04.217 | [CARTA PRECATÓRIA - INTIMAÇÃO - Regularizar Representação - RECLAMADO](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.217+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Regularizar+Representa%C3%A7%C3%A3o+-+RECLAMADO.docx/fe50687f-cc1e-ab21-4a2d-0ec87df5d809) | ✔ | ✔ |  | Juiz(a) |  |
| 04.218 | [CARTA PRECATÓRIA - INTIMAÇÃO - Prosseguimento - RECLAMANTE](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.218+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Prosseguimento+-+RECLAMANTE.docx/ead392aa-4311-922e-efaa-694998f09c19) | ✔ | ✔ |  | Juiz(a) |  |
| 04.219 | [CARTA PRECATÓRIA - INTIMAÇÃO - Leilão](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.219+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Leil%C3%A3o+-+EXEQUENTE.docx/30ac2f20-eed4-21c1-d4d1-b0d56fca3552) | ✔ |  |  | Juiz(a) |  |
| 04.220 | [CARTA PRECATÓRIA - INTIMAÇÃO - Genérica](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.220+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Gen%C3%A9rica.docx/eb349c53-570c-138d-dc6f-f736caac9c91) | ✔ | ✔ |  | Juiz(a) |  |
| 04.221 | [CARTA PRECATÓRIA - PENHORA, AVALIAÇÃO e INTIMAÇÃO - Cumprimento de Sentença - RENAJUD](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.221+CARTA+PRECAT%C3%93RIA+-+PENHORA%2C+AVALIA%C3%87%C3%83O+e+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+RENAJUD.docx/9757c905-0c1b-b2c0-7b8d-be3842aeaf95) | ✔ |  |  | Juiz(a) |  |
| 04.222 | [CARTA PRECATÓRIA - PENHORA, AVALIAÇÃO e INTIMAÇÃO - Execução Extrajudicial - Veículo RENAJUD](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.222+CARTA+PRECAT%C3%93RIA+-+PENHORA%2C+AVALIA%C3%87%C3%83O+e+INTIMA%C3%87%C3%83O+-+Execu%C3%A7%C3%A3o+Extrajudicial+-+RENAJUD.docx/c3244e7a-1ed2-3c45-e9fe-1f302a3c72dc) | ✔ |  |  | Juiz(a) |  |
| 04.223.001 | [CARTA PRECATÓRIA - PENHORA, AVALIAÇÃO e INTIMAÇÃO - Cumprimento de Sentença - Bens Genéricos](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.223.001+CARTA+PRECAT%C3%93RIA+-+PENHORA%2C+AVALIA%C3%87%C3%83O+e+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+Bens+Gen%C3%A9ricos/12094783-84a4-3196-5390-6569850b32e3) | ✔ |  |  | Juiz(a) |  |
| 04.223.002 | [CARTA PRECATÓRIA - PENHORA, AVALIAÇÃO e INTIMAÇÃO - Cumprimento de Sentença - Bem Imóvel](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.223.002+CARTA+PRECAT%C3%93RIA+-+PENHORA%2C+AVALIA%C3%87%C3%83O+e+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+Bem+Im%C3%B3vel.docx/5cf6836b-afc5-bb05-a97a-b84e15adbe89) | ✔ |  |  | Juiz(a) |  |
| 04.224.001 | [CARTA PRECATÓRIA - PENHORA e AVALIAÇÃO - Execução de Título Extrajudicial - Bens Genéricos](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.224.001+CARTA+PRECAT%C3%93RIA+-+PENHORA+e+AVALIA%C3%87%C3%83O+-+Execu%C3%A7%C3%A3o+de+T%C3%ADtulo+Extrajudicial+-+Bens+Gen%C3%A9ricos/cd42f24a-9703-21c6-9a81-268aff484960) | ✔ |  |  | Juiz(a) |  |
| 04.224.002 | [CARTA PRECATÓRIA - PENHORA e AVALIAÇÃO - Execução de Título Extrajudicial - Bem Imóvel](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.224.002+CARTA+PRECAT%C3%93RIA+-+PENHORA+e+AVALIA%C3%87%C3%83O+-+Execu%C3%A7%C3%A3o+de+T%C3%ADtulo+Extrajudicial+-+Bem+Im%C3%B3vel.docx/9b6801b4-c854-4a54-cb9f-6b936a4cf401) | ✔ |  |  | Juiz(a) |  |
| 04.225 | [CARTA PRECATÓRIA - INTIMAÇÃO - Cumprimento de Sentença - Bloqueio SISBAJUD](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.225+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+Bloqueio+SISBAJUD.docx/abd35b2c-4e7d-7fcb-3129-0beb3b175bcc) | ✔ |  |  | Juiz(a) |  |
| 04.226 | [CARTA PRECATÓRIA - INTIMAÇÃO - Cumprimento de Sentença - Penhora no Rosto dos Autos](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.226+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+Penhora+no+Rosto+dos+Autos.docx/398505eb-dfaa-5580-b457-97a165e3189e) | ✔ |  |  | Juiz(a) |  |
| 04.227 | [CARTA PRECATÓRIA - INTIMAÇÃO e AVALIAÇÃO - Cumprimento de Sentença - Penhora de Bem Imóvel](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.227+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+e+AVALIA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+Penhora+de+Bem+Im%C3%B3vel.docx/51929204-b631-b53d-d5e9-49d3adfc61c9) | ✔ |  |  | Juiz(a) |  |
| 04.228 | [CARTA PRECATÓRIA - INTIMAÇÃO, AVALIAÇÃO e DEPÓSITO - Cumprimento de Sentença - Penhora de Veículo por termo](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.228+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O%2C+AVALIA%C3%87%C3%83O+e+DEP%C3%93SITO+-+Cumprimento+de+Senten%C3%A7a+-+Penhora+de+Ve%C3%ADculo+por+termo.docx/699eb479-757b-c5c8-b240-fec9b6ff05a2) | ✔ |  |  | Juiz(a) |  |
| 04.229 | [CARTA PRECATÓRIA - REMOÇÃO, AVALIAÇÃO e DEPÓSITO - Veículo Penhorado](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.229+CARTA+PRECAT%C3%93RIA+-+REMO%C3%87%C3%83O%2C+AVALIA%C3%87%C3%83O+e+DEP%C3%93SITO+-+Ve%C3%ADculo+Penhorado.docx/b466ba2d-e4db-9fec-b35e-50b0e9c96ea6) | ✔ |  |  | Juiz(a) |  |
| 04.230 | [CARTA PRECATÓRIA - INTIMAÇÃO - Impugnação à Contestação](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.230+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Impugna%C3%A7%C3%A3o+%C3%A0+Contesta%C3%A7%C3%A3o.docx/e8a16329-895f-210b-c607-82499a7660af) | ✔ | ✔ |  | Juiz(a) |  |
| 04.231 | [CARTA PRECATÓRIA - CONDUÇÃO - Audiência de Instrução e Julgamento - TESTEMUNHA](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.231+CARTA+PRECAT%C3%93RIA+-+CONDU%C3%87%C3%83O+-+Audi%C3%AAncia+de+Instru%C3%A7%C3%A3o+e+Julgamento+-+TESTEMUNHA.docx/8d7eb4a8-e682-3b3d-2c14-17d10b6752f3) | ✔ | ✔ |  | Juiz(a) |  |
| 04.232 | [CARTA PRECATÓRIA - INTIMAÇÃO - Sentença de Extinção - Condenação Custas (art. 51) - RECLAMANTE](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.232+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Senten%C3%A7a+de+Extin%C3%A7%C3%A3o+-+Condena%C3%A7%C3%A3o+Custas+%28art.+51%29+-+RECLAMANTE.docx/2012c535-7fdc-0d8c-3c0b-6af3d12467b1) | ✔ | ✔ |  | Juiz(a) |  |
| 04.233 | [CARTA PRECATÓRIA - INTIMAÇÃO - Sentença de Homologação](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.233+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Senten%C3%A7a+de+Homologa%C3%A7%C3%A3o.docx/0fd4c7fd-e503-f027-1c22-f5400003d243) | ✔ | ✔ |  | Juiz(a) |  |
| 04.234 | [CARTA PRECATÓRIA - INTIMAÇÃO - Contrarrazões - Recurso Inominado](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.234+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Contrarraz%C3%B5es+-+Recurso+Inominado.docx/31e1e52f-b15a-4a18-c37f-1d3feb4377cc) | ✔ | ✔ |  | Juiz(a) |  |
| 04.235 | [CARTA PRECATÓRIA - CITAÇÃO e INTIMAÇÃO - Contrarrazões - Petição inicial indeferida](https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.235+CARTA+PRECAT%C3%93RIA+-+CITA%C3%87%C3%83O+e+INTIMA%C3%87%C3%83O+-+Contrarraz%C3%B5es+-+Peti%C3%A7%C3%A3o+inicial+indeferida.docx/92ef89c5-641f-eb1d-d37d-73c3eff2cd25) | ✔ |  |  | Juiz(a) |  |
| 04.236 | [CARTA PRECATÓRIA - CITAÇÃO e INTIMAÇÃO - Audiência UNA - RECLAMADO](https://gesprijud.tjpr.jus.br/documents/d/gesprijud/04-236-carta-precatoria-citacao-e-intimacao-audiencia-una-reclamado) | ✔ | ✔ |  | Juiz(a) |  |

### 06. Adjudicação

- **Tipo de cumprimento (PROJUDI):** Auto de Adjudicação, Carta de Adjudicação
- **Tipo de documento:** Carta de Adjudicação
- **Texto integral:** [modelos/06-adjudicacao.md](modelos/06-adjudicacao.md)

| Código | Modelo | JEC | JEFP | JECrim | Assinatura | Obs. |
|---|---|:-:|:-:|:-:|---|---|
| 06.206 | [CARTA DE ADJUDICAÇÃO](https://gesprijud.tjpr.jus.br/documents/52127994/69894924/06.206+CARTA+DE+ADJUDICA%C3%87%C3%83O.docx/5e0c43ff-ad20-8c2c-92c0-602167f7a8ca) | ✔ |  |  | Juiz(a) |  |
| 06.207 | [AUTO DE ADJUDICAÇÃO](https://gesprijud.tjpr.jus.br/documents/52127994/69894924/06.207+AUTO+DE+ADJUDICA%C3%87%C3%83O.docx/2bedfde6-9685-3080-2a4b-c0b371fd99e4) | ✔ |  |  | Juiz(a) |  |

### 07. Mandado

- **Tipo de cumprimento (PROJUDI):** Mandado
- **Tipo de documento:** Mandado
- **Texto integral:** [modelos/07-mandado.md](modelos/07-mandado.md)

| Código | Modelo | JEC | JEFP | JECrim | Assinatura | Obs. |
|---|---|:-:|:-:|:-:|---|---|
| TEMPLATE | [TEMPLATE - MANDADO - JECÍVEL](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/TEMPLATE+-+MANDADO+-+JEC%C3%8DVEL.docx/45396fbc-c58e-7296-e879-13cb46f2dc68) |  |  |  | Servidor por ordem |  |
| 07.200 | [MANDADO - Constatação](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.200+MANDADO+-+Constata%C3%A7%C3%A3o.docx/3a9abf95-2041-25bb-bc24-5b52567b25ed) | ✔ |  |  | Servidor por ordem |  |
| 07.201 | [MANDADO - Remoção](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.201+MANDADO+-+Remo%C3%A7%C3%A3o.docx/f7944d9d-1e8e-bcbb-67c6-5ba6364764c7) | ✔ |  |  | Servidor por ordem |  |
| 07.202 | [MANDADO - CITAÇÃO - IDPJ](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.202+MANDADO+-+CITA%C3%87%C3%83O+-+IDPJ.docx/27fd495f-12ed-a135-9e6a-77156710b0f0) | ✔ |  |  | Servidor por ordem |  |
| 07.203 | [MANDADO - CITAÇÃO - Execução de título extrajudicial](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.203+MANDADO+-+CITA%C3%87%C3%83O+-+Execu%C3%A7%C3%A3o+de+t%C3%ADtulo+extrajudicial.docx/4610cb10-49da-3cb1-ec95-e6a89c2438cd) | ✔ |  |  | Servidor por ordem |  |
| 07.204 | [MANDADO - CITAÇÃO e INTIMAÇÃO - Audiência Conciliação - RECLAMADO P. FÍSICA](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.204+MANDADO+-+CITA%C3%87%C3%83O+e+INTIMA%C3%87%C3%83O+-+Audi%C3%AAncia+-+RECLAMADO+P.+F%C3%8DSICA.docx/40571af3-8469-5c3c-f4e9-de95308aad36) | ✔ |  |  | Servidor por ordem |  |
| 07.205 | [MANDADO - CITAÇÃO e INTIMAÇÃO - Audiência Conciliação - RECLAMADO P. JURÍDICA](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.205+MANDADO+-+CITA%C3%87%C3%83O+e+INTIMA%C3%87%C3%83O+-+Audi%C3%AAncia+-+RECLAMADO+P.+JUR%C3%8DDICA.docx/62dbfb1e-436c-11fd-63e3-a8b12e707ff5) | ✔ |  |  | Servidor por ordem |  |
| 07.206 | Modelo indisponível | | | | — | sem arquivo |
| 07.207 | [MANDADO - INTIMAÇÃO - Audiência Conciliação ou AIJ - RECLAMANTE](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.207+MANDADO+-+INTIMA%C3%87%C3%83O+-+Audi%C3%AAncia+-+RECLAMANTE.docx/90f7914c-2df3-e2b2-9b3c-3e3d225a9893) | ✔ | ✔ |  | Servidor por ordem |  |
| 07.208.001 | [MANDADO - INTIMAÇÃO - Audiência de Instrução e Julgamento - RECLAMADO](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.208.001+MANDADO+-+INTIMA%C3%87%C3%83O+-+Audi%C3%AAncia+de+Instru%C3%A7%C3%A3o+e+Julgamento+-+RECLAMADO/d0a1aaac-3358-aa52-483c-a161c701399b) | ✔ |  |  | Servidor por ordem |  |
| 07.208.002 | [MANDADO - INTIMAÇÃO - Audiência de Instrução e Julgamento - TESTEMUNHA](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.208.002+MANDADO+-+INTIMA%C3%87%C3%83O+-+Audi%C3%AAncia+de+Instru%C3%A7%C3%A3o+e+Julgamento+-+TESTEMUNHA.docx/78d37398-7822-f5c1-2285-89136c77939b) | ✔ | ✔ |  | Servidor por ordem |  |
| 07.209 | [MANDADO - INTIMAÇÃO - Custas por não comparecimento em audiência – RECLAMANTE](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.209+MANDADO+-+INTIMA%C3%87%C3%83O+-+Custas+por+n%C3%A3o+comparecimento+em+audi%C3%AAncia+-+RECLAMANTE.docx/98c90644-e345-1724-0e08-b94ef106ec2c) | ✔ | ✔ |  | Servidor por ordem |  |
| 07.210 | [MANDADO - INTIMAÇÃO - Decisão Liminar](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.210+MANDADO+-+INTIMA%C3%87%C3%83O+-+Decis%C3%A3o+Liminar.docx/aaddba90-4dcc-233b-4f2d-455ce648d0da) | ✔ | ✔ |  | Servidor por ordem |  |
| 07.211 | [MANDADO - INTIMAÇÃO - Sentença - RECLAMADO](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.211+MANDADO+-+INTIMA%C3%87%C3%83O+-+Senten%C3%A7a+-+RECLAMADO.docx/de131eb0-1e2d-207d-1dc2-3377aaeea6b5) | ✔ | ✔ |  | Servidor por ordem |  |
| 07.212 | [MANDADO - INTIMAÇÃO - Sentença - RECLAMANTE](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.212+MANDADO+-+INTIMA%C3%87%C3%83O+-+Senten%C3%A7a+-+RECLAMANTE.docx/d967678e-8714-0bef-cddb-72a8dbb75793) | ✔ |  |  | Servidor por ordem |  |
| 07.213 | [MANDADO - INTIMAÇÃO - Cumprimento de Sentença - RECLAMANTE](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.213+MANDADO+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+RECLAMANTE.docx/8d15463a-071a-f22c-7a5c-238e975eba42) | ✔ |  |  | Servidor por ordem |  |
| 07.214 | [MANDADO - INTIMAÇÃO - Cumprimento de Sentença - RECLAMADO](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.214+MANDADO+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+RECLAMADO.docx/805c6e00-8e18-e722-f729-cc5e8501d7da) | ✔ |  |  | Servidor por ordem |  |
| 07.215.001 | [MANDADO - INTIMAÇÃO - Execução de Título Extrajudicial - Audiência Pós Penhora - EXECUTADO](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.215.001+MANDADO+-+INTIMA%C3%87%C3%83O+-+Execu%C3%A7%C3%A3o+de+T%C3%ADtulo+Extrajudicial+-+Audi%C3%AAncia+P%C3%B3s+Penhora+-+EXECUTADO/d4213bec-8150-886c-c7c4-39232ae16d55) | ✔ |  |  | Servidor por ordem |  |
| 07.215.002 | [MANDADO - INTIMAÇÃO - Execução de Título Extrajudicial - Bloqueio SISBAJUD - Audiência Pós Penhora - EXECUTADO](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.215.002+MANDADO+-+INTIMA%C3%87%C3%83O+-+Execu%C3%A7%C3%A3o+de+T%C3%ADtulo+Extrajudicial+-+Bloqueio+SISBAJUD+-+Audi%C3%AAncia+P%C3%B3s+Penhora+-+EXECUTADO.docx/d2d4483d-8200-20a5-8d74-fdde9b338476) | ✔ |  |  | Servidor por ordem |  |
| 07.216 | [MANDADO - INTIMAÇÃO - Regularizar Representação - RECLAMANTE](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.216+MANDADO+-+INTIMA%C3%87%C3%83O+-+Regularizar+Representa%C3%A7%C3%A3o+-+RECLAMANTE.docx/b2a697a6-9042-cea5-6438-013c02cdc07c) | ✔ | ✔ |  | Servidor por ordem |  |
| 07.217 | [MANDADO - INTIMAÇÃO - Regularizar Representação - RECLAMADO](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.217+MANDADO+-+INTIMA%C3%87%C3%83O+-+Regularizar+Representa%C3%A7%C3%A3o+-+RECLAMADO.docx/26d9d59f-2e1b-739f-cff2-2f210b48fe90) | ✔ | ✔ |  | Servidor por ordem |  |
| 07.218 | [MANDADO - INTIMAÇÃO - Prosseguimento - RECLAMANTE](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.218+MANDADO+-+INTIMA%C3%87%C3%83O+-+Prosseguimento+-+RECLAMANTE.docx/34127a38-0299-d09e-eef2-36425ba34839) | ✔ | ✔ |  | Servidor por ordem |  |
| 07.219 | [MANDADO - INTIMAÇÃO - Leilão](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.219+MANDADO+-+INTIMA%C3%87%C3%83O+-+Leil%C3%A3o+-+EXEQUENTE.docx/852199d2-a09a-2e77-3859-f01c33a1cb1c) | ✔ |  |  | Servidor por ordem |  |
| 07.220 | [MANDADO - INTIMAÇÃO - Genérica](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.220+MANDADO+-+INTIMA%C3%87%C3%83O+-+Gen%C3%A9rica.docx/26f0050c-90f8-0abd-1a51-1f87fc1f9fdf) | ✔ | ✔ |  | Servidor por ordem |  |
| 07.221 | [MANDADO - PENHORA, AVALIAÇÃO e INTIMAÇÃO - Cumprimento de Sentença - Veículo RENAJUD](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.221+MANDADO+-+PENHORA%2C+AVALIA%C3%87%C3%83O+e+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+RENAJUD.docx/b4bdefdb-a235-6a27-a01d-b3d1fdbc150d) | ✔ |  |  | Servidor por ordem |  |
| 07.222 | [MANDADO - PENHORA e AVALIAÇÃO - Execução de Título Extrajudicial - Veículo RENAJUD](https://gesprijud.tjpr.jus.br/documents/d/gesprijud/07-222-mandado-penhora-e-avaliacao-execucao-de-titulo-extrajudicial-veiculo-renajud) | ✔ |  |  | Servidor por ordem |  |
| 07.223.001 | [MANDADO - PENHORA, AVALIAÇÃO e INTIMAÇÃO - Cumprimento de Sentença - Bens genéricos](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.223.001+MANDADO+-+PENHORA%2C+AVALIA%C3%87%C3%83O+e+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+Bens+gen%C3%A9ricos/ac3fc3d6-8318-293b-58ff-f90d932d6afd) | ✔ |  |  | Servidor por ordem |  |
| 07.223.002 | [MANDADO - PENHORA, AVALIAÇÃO e INTIMAÇÃO - Cumprimento de Sentença - Bem Imóvel](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.223.002+MANDADO+-+PENHORA%2C+AVALIA%C3%87%C3%83O+e+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+Bem+Im%C3%B3vel.docx/452b864c-f49f-b038-3b93-0e2ba6821589) | ✔ |  |  | Servidor por ordem |  |
| 07.224.001 | [MANDADO - PENHORA e AVALIAÇÃO - Execução de Título Extrajudicial - Bens genéricos](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.224.001+MANDADO+-+PENHORA+e+AVALIA%C3%87%C3%83O+-+Execu%C3%A7%C3%A3o+de+T%C3%ADtulo+Extrajudicial+-+Bens+gen%C3%A9ricos/43c2a16d-2ff9-6450-7796-7ea44339cbdd) | ✔ |  |  | Servidor por ordem |  |
| 07.224.002 | [MANDADO - PENHORA e AVALIAÇÃO - Execução de Título Extrajudicial - Bem Imóvel](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.224.002+MANDADO+-+PENHORA+e+AVALIA%C3%87%C3%83O+-+Execu%C3%A7%C3%A3o+de+T%C3%ADtulo+Extrajudicial+-+Bem+Im%C3%B3vel.docx/787d481c-4c7d-c38a-40bd-2b97f0a2bd00) | ✔ |  |  | Servidor por ordem |  |
| 07.225 | [MANDADO - INTIMAÇÃO - Cumprimento de Sentença - Bloqueio SISBAJUD](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.225+MANDADO+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+Bloqueio+SISBAJUD.docx/4f118c17-a75d-fd4d-6b95-d22f28227997) | ✔ |  |  | Servidor por ordem |  |
| 07.226 | [MANDADO - INTIMAÇÃO - Cumprimento de Sentença - Penhora no Rosto dos Autos](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.226+MANDADO+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+Penhora+no+Rosto+dos+Autos.docx/5ea92925-c6b4-2b5b-00f4-c284c2e89678) | ✔ |  |  | Servidor por ordem |  |
| 07.227 | [MANDADO - INTIMAÇÃO e AVALIAÇÃO - Cumprimento de Sentença - Penhora de Bem Imóvel por termo](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.227+MANDADO+-+INTIMA%C3%87%C3%83O+e+AVALIA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+Penhora+de+Bem+Im%C3%B3vel+por+termo.docx/7300009b-a2cc-b1d2-0fea-23c3b2f69f4c) | ✔ |  |  | Servidor por ordem |  |
| 07.228 | [MANDADO - INTIMAÇÃO, AVALIAÇÃO e DEPÓSITO - Cumprimento de Sentença - Penhora de Veículo por termo](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.228+MANDADO+-+INTIMA%C3%87%C3%83O%2C+AVALIA%C3%87%C3%83O+e+DEP%C3%93SITO+-+Cumprimento+de+Senten%C3%A7a+-+Penhora+de+Ve%C3%ADculo+por+termo.docx/e9fd0918-5c9a-59e3-c3b8-084ef7fb25f2) | ✔ |  |  | Servidor por ordem |  |
| 07.229 | [MANDADO - REMOÇÃO, AVALIAÇÃO e DEPÓSITO - Veículo Penhorado](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.229+MANDADO+-+REMO%C3%87%C3%83O%2C+AVALIA%C3%87%C3%83O+e+DEP%C3%93SITO+-+Ve%C3%ADculo+Penhorado.docx/9ab3831f-7cd5-6c0a-33e6-750dcc75f3cf) | ✔ |  |  | Servidor por ordem |  |
| 07.230 | [MANDADO - INTIMAÇÃO - Impugnação à Contestação](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.230+MANDADO+-+INTIMA%C3%87%C3%83O+-+Impugna%C3%A7%C3%A3o+%C3%A0+Contesta%C3%A7%C3%A3o.docx/3ef90482-dc14-0e53-aa04-3a7b1ad696b0) | ✔ | ✔ |  | Servidor por ordem |  |
| 07.231 | [MANDADO - CONDUÇÃO - Audiência de Instrução e Julgamento - TESTEMUNHA](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.231+MANDADO+-+CONDU%C3%87%C3%83O+-+Audi%C3%AAncia+de+Instru%C3%A7%C3%A3o+e+Julgamento+-+TESTEMUNHA.docx/380a9cb8-9578-e589-73e7-7952d650dd9d) | ✔ | ✔ |  | Servidor por ordem |  |
| 07.232 | [MANDADO - INTIMAÇÃO - Sentença de Extinção - Condenação em Custas (art. 51) - RECLAMANTE](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.232+MANDADO+-+INTIMA%C3%87%C3%83O+-+Senten%C3%A7a+de+Extin%C3%A7%C3%A3o+-+Condena%C3%A7%C3%A3o+em+Custas+%28art.+51%29+-+RECLAMANTE.docx/c94e5b78-b1f2-db6c-2553-fcbaad4b4859) | ✔ | ✔ |  | Servidor por ordem |  |
| 07.233 | [MANDADO - INTIMAÇÃO - Sentença de Homologação](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.233+MANDADO+-+INTIMA%C3%87%C3%83O+-+Senten%C3%A7a+de+Homologa%C3%A7%C3%A3o.docx/5b482c79-6c18-3f5b-e77e-247fe8030afa) | ✔ | ✔ |  | Servidor por ordem |  |
| 07.234 | [MANDADO - INTIMAÇÃO - Contrarrazões - Recurso Inominado](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.234+MANDADO+-+INTIMA%C3%87%C3%83O+-+Contrarraz%C3%B5es+-+Recurso+Inominado.docx/3a542412-f4d0-b448-61ad-711d355663ec) | ✔ | ✔ |  | Servidor por ordem |  |
| 07.235 | [MANDADO - CITAÇÃO e INTIMAÇÃO - Contrarrazões - Petição inicial indeferida](https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.235+MANDADO+-+CITA%C3%87%C3%83O+e+INTIMA%C3%87%C3%83O+-+Contrarraz%C3%B5es+-+Peti%C3%A7%C3%A3o+inicial+indeferida.docx/9bea1487-c2fd-89c9-3c85-31aa1acd8254) | ✔ |  |  | Servidor por ordem |  |
| 07.236 | [MANDADO - CITAÇÃO e INTIMAÇÃO - Audiência UNA - RECLAMADO](https://gesprijud.tjpr.jus.br/documents/d/gesprijud/07-236-mandado-citacao-e-intimacao-audiencia-una-reclamado) | ✔ | ✔ |  | Servidor por ordem | Novo |

### 08. Ofício

- **Tipo de cumprimento (PROJUDI):** Ofício
- **Tipo de documento:** Ofício
- **Texto integral:** [modelos/08-oficio.md](modelos/08-oficio.md)

| Código | Modelo | JEC | JEFP | JECrim | Assinatura | Obs. |
|---|---|:-:|:-:|:-:|---|---|
| TEMPLATE | [TEMPLATE - OFÍCIO – JECÍVEL](https://gesprijud.tjpr.jus.br/documents/52127994/69894930/TEMPLATE+-+OF%C3%8DCIO.docx/e9be4d7c-cfe8-185d-72c7-42f314575057) |  |  |  | Servidor por ordem |  |
| 08.200 | [OFÍCIO - Genérico](https://gesprijud.tjpr.jus.br/documents/52127994/69894930/08.200+OF%C3%8DCIO+-+Gen%C3%A9rico.docx/c8e20935-fe01-7519-4f46-92925087cf7d) | ✔ | ✔ |  | Servidor por ordem |  |
| 08.202 | [OFÍCIO - OUTRAS ENTIDADES - Busca de endereço](https://gesprijud.tjpr.jus.br/documents/52127994/69894930/08.202+OF%C3%8DCIO+-+OUTRAS+ENTIDADES+-+Busca+de+endere%C3%A7o.docx/bd1577c6-9350-fc00-4ce5-dd426ccf8285) | ✔ | ✔ |  | Servidor por ordem |  |
| 08.210 | [OFÍCIO - TABELIONATO - Protesto](https://gesprijud.tjpr.jus.br/documents/d/gesprijud/08-210-oficio-tabelionato-protesto-1) | ✔ |  |  | Servidor por ordem |  |
| 08.212 | [OFÍCIO - OUTRO JUIZO - Alteração de titularidade de conta (Juiz)](https://gesprijud.tjpr.jus.br/documents/52127994/69894930/08.212+OF%C3%8DCIO+-+OUTRO+JUIZO+-+Altera%C3%A7%C3%A3o+de+titularidade+de+conta+%28Juiz%29.docx/b7255cf1-1812-a03f-aca8-0d987e1257fe) | ✔ | ✔ |  | Juiz(a) |  |
| 08.213 | [OFÍCIO - OUTRO JUÍZO - Penhora no rosto dos autos (Juiz)](https://gesprijud.tjpr.jus.br/documents/52127994/69894930/08.213+OF%C3%8DCIO+-+OUTRO+JU%C3%8DZO+-+Penhora+no+rosto+dos+autos+%28Juiz%29.docx/d7a1dc0b-5880-ee9e-9b3d-97a4e74ff715) | ✔ |  |  | Juiz(a) |  |
| 08.214 | [OFÍCIO - OUTRO JUÍZO - Informa anotação de penhora no rosto dos autos (Juiz)](https://gesprijud.tjpr.jus.br/documents/d/gesprijud/08-214-oficio-outro-juizo-informa-anotacao-de-penhora-no-rosto-dos-autos) | ✔ |  |  | Servidor por ordem |  |
| 08.215 | [OFÍCIO - OUTRO JUÍZO - Solicita resultado de leilão e reserva de valor](https://gesprijud.tjpr.jus.br/documents/d/gesprijud/08-215-oficio-outro-juizo-solicita-resultado-de-leilao-e-reserva-de-valor) | ✔ |  |  | Servidor por ordem |  |
| 08.216 | [OFÍCIO - CEF - Transferir depósito judicial a outro Juízo (Juiz)](https://gesprijud.tjpr.jus.br/documents/52127994/69894930/08.216+OF%C3%8DCIO+-+CEF+-+Transferir+dep%C3%B3sito+judicial+%C3%A0+outro+Ju%C3%ADzo+%28Juiz%29.docx/a72e6846-566a-3ff0-7b47-d957369eea79) | ✔ | ✔ |  | Juiz(a) |  |
| 08.217.000 | [OFÍCIO - CEF - Corrigir cadastro de conta judicial (Juiz)](https://gesprijud.tjpr.jus.br/documents/52127994/69894930/08.217.000+OF%C3%8DCIO+-+CEF+-+Corrigir+cadastro+de+conta+judicial+%28Juiz%29.docx/50a853d5-2c95-6f59-7a50-31be8478430c) | ✔ | ✔ |  | Juiz(a) |  |
| 08.217.001 | [OFÍCIO - CEF - Solicitação de informação sobre conta migrada](https://gesprijud.tjpr.jus.br/documents/52127994/69894930/08.217.001+OF%C3%8DCIO+-+CEF+-+Solicita%C3%A7%C3%A3o+de+informa%C3%A7%C3%A3o+sobre+conta+migrada.docx/38dc18a8-63af-1524-fd5e-ee477dadbcc5) | ✔ | ✔ |  | Servidor por ordem |  |
| 08.221.002 | [OFÍCIO - SCPC - Informações históricas](https://gesprijud.tjpr.jus.br/documents/52127994/69894930/08.221.002+OF%C3%8DCIO+-+SCPC+-+Informa%C3%A7%C3%B5es+hist%C3%B3ricas.docx/d2f7b05b-52f0-2dec-497e-91e03be778e4) | ✔ |  |  | Servidor por ordem |  |
| 08.225 | [OFÍCIO - INSTITUIÇÃO FINANCEIRA - Informa penhora financeira e solicita informações sobre alienação fiduciária](https://gesprijud.tjpr.jus.br/documents/52127994/69894930/08.225+OF%C3%8DCIO+-+INSTITUI%C3%87%C3%83O+FINANCEIRA+-+Informa+penhora+financeira+e+solicita+informa%C3%A7%C3%B5es+sobre+aliena%C3%A7%C3%A3o+fiduci%C3%A1ria.docx/b70e6f2c-5794-c0f3-a7a0-76d547b4e4cc) | ✔ |  |  | Servidor por ordem |  |
| 08.226 | [OFÍCIO - INSTITUIÇÃO FINANCEIRA - Solicita informações sobre ativo financeiro bloqueado no SISBAJUD](https://gesprijud.tjpr.jus.br/documents/52127994/69894930/08.226+OF%C3%8DCIO+-+INSTITUI%C3%87%C3%83O+FINANCEIRA+-+Solicita+informa%C3%A7%C3%B5es+sobre+ativo+financeiro+bloqueado+no+SISBAJUD.docx/51106670-ce06-c2ee-51b0-3db89e5bfac7) | ✔ |  |  | Servidor por ordem |  |
| 08.228 | [OFÍCIO - POLÍCIA MILITAR - Reforço Policial - Diligência Oficial de Justiça (Juiz)](https://gesprijud.tjpr.jus.br/documents/52127994/69894930/08.228+OF%C3%8DCIO+-+POL%C3%8DCIA+MILITAR+-+Refor%C3%A7o+Policial+-+Dilig%C3%AAncia+Oficial+de+Justi%C3%A7a+%28Juiz%29.docx/972246ad-bcc3-dfd1-96f8-e0b183cffc7a) | ✔ | ✔ |  | Juiz(a) |  |
| 08.230.001 | [OFÍCIO - Requisição de testemunha - Servidor Público](https://gesprijud.tjpr.jus.br/documents/52127994/69894930/08.230.001+OF%C3%8DCIO+-+Requisi%C3%A7%C3%A3o+de+testemunha+-+Servidor+P%C3%BAblico.docx/c199f33b-e016-e28a-34a1-9f3c88c67230) | ✔ | ✔ |  | Juiz(a) |  |
| 08.231 | Modelo indisponível | | | | — | sem arquivo |
| 08.232 | [OFÍCIO - INSS - Consultas e comunicação de ordens judiciais - Gerência Executiva](https://gesprijud.tjpr.jus.br/documents/52127994/69894930/08.232+OF%C3%8DCIO+-+INSS+-+Consultas+e+comunica%C3%A7%C3%A3o+de+ordens+judiciais+-+Ger%C3%AAncia+Executiva.docx/09afc4eb-7398-5c7e-2217-9d64c71b1c9e) | ✔ | ✔ |  | Servidor por ordem |  |
| 08.233 | Modelo indisponível | | | | — | sem arquivo |
| 08.234 | [OFÍCIO - JUÍZO DEPRECADO - Solicita informações de CP física](https://gesprijud.tjpr.jus.br/documents/52127994/69894930/08.234+OF%C3%8DCIO+-+JU%C3%8DZO+DEPRECADO+-+Solicita+informa%C3%A7%C3%B5es+de+CP+f%C3%ADsica.docx/1de4b937-1c1e-bb7c-e56c-98b0edf63321) | ✔ | ✔ |  | Servidor por ordem |  |
| 08.236 | [OFÍCIO - Reiteração](https://gesprijud.tjpr.jus.br/documents/52127994/69894930/08.236+OF%C3%8DCIO+-+Reitera%C3%A7%C3%A3o.docx/223a387f-bff3-b253-0114-a74e61ce1776) | ✔ | ✔ |  | Servidor por ordem |  |
| 08.242.002 | [OFÍCIO - EMPREGADOR - Penhora em folha - Alimentos](https://gesprijud.tjpr.jus.br/documents/52127994/69894930/08.242.002+OF%C3%8DCIO+-+EMPREGADOR+-+Penhora+em+folha+-+Alimentos.docx/07af8426-5618-9f00-22eb-7176909c2ca1) | ✔ |  |  | Servidor por ordem |  |
| 08.243 | [OFÍCIO - JUÍZO DEPRECANTE - Devolução de Carta Precatória (CP)](https://gesprijud.tjpr.jus.br/documents/d/gesprijud/08-243-oficio-juizo-deprecante-devolucao-de-carta-precatoria-cp-) | ✔ | ✔ | ✔ | Servidor por ordem | Novo |

### 09. Termos

- **Tipo de cumprimento (PROJUDI):** Termo, Termo de Caução, Termo de Compromisso, Termo de Levantamento de Penhora, Termo de Penhora
- **Tipo de documento:** Termo
- **Texto integral:** [modelos/09-termos.md](modelos/09-termos.md)

| Código | Modelo | JEC | JEFP | JECrim | Assinatura | Obs. |
|---|---|:-:|:-:|:-:|---|---|
| TEMPLATE | [TEMPLATE - TERMO - JECÍVEL](https://gesprijud.tjpr.jus.br/documents/52127994/69894933/TEMPLATE+-+TERMO.docx/8f5e0b63-36f9-8b3b-b88a-e3edbb5758d8) |  |  |  | Servidor por ordem |  |
| 09.202 | [TERMO - Compromisso de Oficial Ad-Hoc](https://gesprijud.tjpr.jus.br/documents/52127994/69894933/09.202+TERMO+-+Compromisso+de+Oficial+Ad-Hoc.docx/5dd03df2-64ec-45e6-a365-e292483b6484) | ✔ | ✔ |  | Juiz(a) ou Servidor por ordem |  |
| 09.203 | [TERMO - Entrega](https://gesprijud.tjpr.jus.br/documents/d/gesprijud/09-203-termo-entrega) | ✔ |  |  | Servidor por ordem | Novo |
| 09.207 | [TERMO - Retificação](https://gesprijud.tjpr.jus.br/documents/52127994/69894933/09.207+TERMO+-+Retifica%C3%A7%C3%A3o.docx/be7d61ae-ebb7-86cf-0d47-c66e1efec610) | ✔ | ✔ |  | Servidor por ordem |  |
| 09.210 | [TERMO - Caução - Depósito de valores](https://gesprijud.tjpr.jus.br/documents/52127994/69894933/09.210+TERMO+-+Cau%C3%A7%C3%A3o+-+Dep%C3%B3sito+de+valores.docx/690134b5-1f1d-60be-8fb3-54e323ebc131) | ✔ |  |  | Servidor por ordem |  |
| 09.215 | [TERMO - Penhora - Rosto dos autos](https://gesprijud.tjpr.jus.br/documents/52127994/69894933/09.215+TERMO+-+Penhora+-+Rosto+dos+autos.docx/73643e0d-f437-a261-c0b6-a82d9d077ec5) | ✔ |  |  | Servidor por ordem |  |
| 09.216 | [TERMO - Arresto - Veículo](https://gesprijud.tjpr.jus.br/documents/52127994/69894933/09.216+TERMO+-+Arresto+-+Ve%C3%ADculo.docx/863bb3b8-2374-2165-6a3f-150fdda7cac8) | ✔ |  |  | Servidor por ordem |  |
| 09.217 | [TERMO - Penhora - Veículo](https://gesprijud.tjpr.jus.br/documents/52127994/69894933/09.217+TERMO+-+Penhora+-+Ve%C3%ADculo.docx/6eb5147d-9ea4-50c5-3031-8ac6462b3aea) | ✔ |  |  | Servidor por ordem |  |
| 09.218 | [TERMO - Arresto - Veículo alienado](https://gesprijud.tjpr.jus.br/documents/52127994/69894933/09.218+TERMO+-+Arresto+-+Ve%C3%ADculo+alienado.docx/d39fc67e-2eac-ae01-60c7-2e02353119d5) | ✔ |  |  | Servidor por ordem |  |
| 09.219 | [TERMO - Penhora dos direitos - Veículo alienado](https://gesprijud.tjpr.jus.br/documents/52127994/69894933/09.219+TERMO+-+Penhora+dos+direitos+-+Ve%C3%ADculo+alienado.docx/e7969cfe-590a-9693-0a2a-be624db250c7) | ✔ |  |  | Servidor por ordem |  |
| 09.220 | [TERMO - Levantamento de penhora - Veículo](https://gesprijud.tjpr.jus.br/documents/52127994/69894933/09.220+TERMO+-+Levantamento+de+penhora+-+Ve%C3%ADculo.docx/254aaadd-73e6-429c-18b6-fb174e3285d6) | ✔ |  |  | Servidor por ordem |  |
| 09.221 | [TERMO - Penhora - Bem Imóvel](https://gesprijud.tjpr.jus.br/documents/52127994/69894933/09.221+TERMO+-+Penhora+-+Bem+Im%C3%B3vel.docx/d44e20da-5421-32f8-d98c-fe478c9eeaf2) | ✔ |  |  | Servidor por ordem |  |
| 09.222 | [TERMO - Levantamento de penhora - Bem Imóvel](https://gesprijud.tjpr.jus.br/documents/52127994/69894933/09.222+TERMO+-+Levantamento+de+penhora+-+Bem+Im%C3%B3vel.docx/1ff2a09f-78cf-0d9e-8462-31dd8259b1d5) | ✔ |  |  | Servidor por ordem |  |
| 09.234 | [TERMO - Compromisso de Depositário Fiel](https://gesprijud.tjpr.jus.br/documents/52127994/69894933/09.234+TERMO+DE+COMPROMISSO+-+Deposit%C3%A1rio+Fiel.docx/87766902-9d11-1229-bed8-49832245aa0b) | ✔ |  | ✔ | Servidor por ordem |  |
| 09.235 | [TERMO - OUTRO JUÍZO - Penhora no rosto dos autos](https://gesprijud.tjpr.jus.br/documents/d/gesprijud/09-235-termo-outro-juizo-penhora-no-rosto-dos-autos) | ✔ |  |  | Servidor por ordem | Novo |

### 13. Certidão

- **Tipo de cumprimento (PROJUDI):** Certidão, Certidão de Crédito Judicial, Certidão de Dívida, Certidão de Honorários, Certidão Explicativa
- **Tipo de documento:** Certidão
- **Texto integral:** [modelos/13-certidao.md](modelos/13-certidao.md)

| Código | Modelo | JEC | JEFP | JECrim | Assinatura | Obs. |
|---|---|:-:|:-:|:-:|---|---|
| TEMPLATE | [TEMPLATE - CERTIDÃO](https://gesprijud.tjpr.jus.br/documents/52127994/69894936/TEMPLATE+-+CERTID%C3%83O.docx/e4b17aa6-fde9-f139-5c23-77c42076a25a) |  |  |  | Servidor |  |
| 13.200 | [CERTIDÃO EXPLICATIVA](https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.200+CERTID%C3%83O+EXPLICATIVA.docx/99df620a-2399-926f-be89-ff1e3c6982b5) | ✔ | ✔ | ✔ | Servidor |  |
| 13.201 | [CERTIDÃO DE HONORÁRIOS - Dativo](https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.201+CERTID%C3%83O+DE+HONOR%C3%81RIOS+-+Dativo.docx/01ca8104-648d-73b3-107e-47b9362756a8) | ✔ | ✔ | ✔ | Juiz(a) ou Servidor | Atualizado em 21/02/2025 |
| 13.202 | [CERTIDÃO - Comunicação em Secretaria](https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.202+CERTID%C3%83O+-+Comunica%C3%A7%C3%A3o+em+Secretaria.docx/8740b53d-2f48-053e-cabb-5f5b8553890e) | ✔ | ✔ | ✔ | Servidor |  |
| 13.203 | [CERTIDÃO - Comunicação por E-mail - NEGATIVA](https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.203+CERTID%C3%83O+-+Comunica%C3%A7%C3%A3o+por+E-mail+-+NEGATIVA.docx/e36cafcf-fa53-483c-1ef8-6712b164b15a) | ✔ | ✔ | ✔ | Servidor | Atualizado em 16/10/2026 |
| 13.204 | [CERTIDÃO - Comunicação por E-mail - POSITIVA](https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.204+CERTID%C3%83O+-+Comunica%C3%A7%C3%A3o+por+E-mail+-+POSITIVA.docx/ebff8b63-777d-263e-3aa9-31c0b23fadde) | ✔ | ✔ | ✔ | Servidor | Atualizado em 16/10/2026 |
| 13.205 | [CERTIDÃO - Comunicação por WhatsApp - NEGATIVA](https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.205+CERTID%C3%83O+-+Comunica%C3%A7%C3%A3o+por+WhatsApp+-+NEGATIVA.docx/8a7594e5-e012-4ff3-e6a5-20e16be4aab4) | ✔ | ✔ | ✔ | Servidor | Atualizado em 16/10/2026 |
| 13.206 | [CERTIDÃO - Comunicação por WhatsApp - POSITIVA](https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.206+CERTID%C3%83O+-+Comunica%C3%A7%C3%A3o+por+WhatsApp+-+POSITIVA.docx/0270f34d-7e5e-5530-e640-d521443965ff) | ✔ | ✔ | ✔ | Servidor | Atualizado em 16/10/2026 |
| 13.207 | [CERTIDÃO - Comunicação por telefone - POSITIVA](https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.207+CERTID%C3%83O+-+Comunica%C3%A7%C3%A3o+por+telefone+-+POSITIVA.docx/094abdcf-a48b-24e1-b6d1-9ffcdac2c14f) | ✔ | ✔ | ✔ | Servidor | Atualizado em 16/10/2026 |
| 13.208 | [CERTIDÃO - Cobrança devolução de autos - JUIZ LEIGO](https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.208+CERTID%C3%83O+-+Cobran%C3%A7a+devolu%C3%A7%C3%A3o+de+autos+-+JUIZ+LEIGO.docx/b0d27fc7-0e4d-090d-707b-acd879326ef0) | ✔ | ✔ | ✔ | Servidor |  |
| 13.209 | [CERTIDÃO - Cobrança ao Oficial de Justiça](https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.209+CERTID%C3%83O+-+Cobran%C3%A7a+ao+Oficial+de+Justi%C3%A7a.docx/6b43ee1d-a158-9f15-e743-44ba391859ee) | ✔ | ✔ | ✔ | Servidor |  |
| 13.210 | [CERTIDÃO - Suspeita de Prevenção](https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.210+CERTID%C3%83O+-+Suspeita+de+Preven%C3%A7%C3%A3o.docx/84a7b5dc-1b5e-30ea-e35e-640ab9e644c1) | ✔ | ✔ | ✔ | Servidor |  |
| 13.211 | [CERTIDÃO - Retirada de pauta - Suspeita de Prevenção](https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.211+CERTID%C3%83O+-+Retirada+de+Pauta+-+Suspeita+de+Preven%C3%A7%C3%A3o.docx/3125afa1-ddd8-2076-f452-0c72b57864a7) | ✔ | ✔ | ✔ | Servidor |  |
| 13.212 | [CERTIDÃO - Retirada de pauta - Negativa de citação](https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.212+CERTID%C3%83O+-+Retirada+de+pauta+-+Negativa+de+cita%C3%A7%C3%A3o.docx/8137dd81-d2ea-cdd4-e6d4-83f2db39ca84) | ✔ | ✔ | ✔ | Servidor |  |
| 13.213 | [CERTIDÃO - Retirada de pauta - Declínio de competência e Redistribuição](https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.213+CERTID%C3%83O+-+Retirada+de+pauta+-+Decl%C3%ADnio+de+compet%C3%AAncia+e+Redistribui%C3%A7%C3%A3o.docx/fdf181c1-ffa4-b1f3-f70b-afb21c939565) | ✔ | ✔ | ✔ | Servidor |  |
| 13.214 | [CERTIDÃO - Retirada de pauta - Magistrado](https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.214+CERTID%C3%83O+-+Retirada+de+pauta+-+Magistrado.docx/c2a32e3c-94b1-5f0f-4f09-22079a71d3c7) | ✔ | ✔ | ✔ | Servidor |  |
| 13.215 | [CERTIDÃO - Redesignação de audiência - Suspensão de expediente](https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.215+CERTID%C3%83O+-+Redesigna%C3%A7%C3%A3o+de+audi%C3%AAncia+-+Suspens%C3%A3o+de+expediente.docx/39299138-9829-3388-7ec9-317c18dcbbf2) | ✔ | ✔ | ✔ | Servidor |  |
| 13.216 | [CERTIDÃO - Recebimento pela Secretaria - Bem ou Objeto](https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.216+CERTID%C3%83O+-+Recebimento+pela+Secretaria+-+Bem+ou+Objeto.docx/2050c8d5-d5cc-1853-937f-a4d04acbe83a) | ✔ | ✔ | ✔ | Servidor |  |
| 13.217 | [CERTIDÃO - Tempestividade e Preparo Recursal](https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.217+CERTID%C3%83O+-+Tempestividade+e+Preparo+Recursal.docx/4dbf565c-e35f-8def-8cd4-884dd49d04ef) | ✔ | ✔ |  | Servidor |  |
| 13.218 | [CERTIDÃO - Tempestividade e Preparo Recursal - Pedido JUSTIÇA GRATUITA](https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.218+CERTID%C3%83O+-+Tempestividade+e+Preparo+Recursal+-+Pedido+JUSTI%C3%87A+GRATUITA.docx/6f452677-0ec0-96b6-dddc-d845a0f5eaea) | ✔ | ✔ |  | Servidor |  |
| 13.219 | [CERTIDÃO - Instruções para audiência virtual (parte com advogado)](https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.219+CERTID%C3%83O+-+Instru%C3%A7%C3%B5es+para+audi%C3%AAncia+virtual+%28parte+com+advogado%29.docx/bd32c76b-a535-f302-3159-194950b82854) | ✔ | ✔ | ✔ | — |  |
| 13.221 | [CERTIDÃO - Averbação Premonitória - Execução de Título Extrajudicial ou Cumprimento de Sentença](https://gesprijud.tjpr.jus.br/documents/d/gesprijud/13-221-certidao-averbacao-premonitoria-execucao-de-titulo-extrajudicial-ou-cumprimento-de-sentenca) | ✔ | ✔ |  | Servidor | Novo |
| 13.222 | [CERTIDÃO - Averbação Premonitória - Processo de Conhecimento](https://gesprijud.tjpr.jus.br/documents/d/gesprijud/13-222-certidao-averbacao-premonitoria-processo-de-conhecimento) | ✔ | ✔ |  | Servidor | Novo |

### 14. Comunicação em Carta Precatória

- **Tipo de cumprimento (PROJUDI):** —
- **Tipo de documento:** Cumprimento
- **Texto integral:** [modelos/14-comunicacao-em-carta-precatoria.md](modelos/14-comunicacao-em-carta-precatoria.md)

| Código | Modelo | JEC | JEFP | JECrim | Assinatura | Obs. |
|---|---|:-:|:-:|:-:|---|---|
| TEMPLATE | [TEMPLATE - COMUNICAÇÃO EM CARTA PRECATÓRIA](https://gesprijud.tjpr.jus.br/documents/52127994/69894953/TEMPLATE+-+COMUNICA%C3%87%C3%83O+PROJUDI+-+CP+-+JEC%C3%8DVEL.docx/826d4bf4-83b1-15d8-5c23-7c3e816011a7) |  |  |  | Servidor |  |
| 14.200 | [COMUNICAÇÃO PROJUDI - Precatória - Comunica Audiência](https://gesprijud.tjpr.jus.br/documents/52127994/69894953/14.200+COMUNICA%C3%87%C3%83O+PROJUDI+-+Precat%C3%B3ria+-+Comunica+Audi%C3%AAncia.docx/73a23989-5e61-eb9a-3c92-c79ac0077c42) | ✔ | ✔ | ✔ | Servidor |  |
| 14.201 | [COMUNICAÇÃO PROJUDI - Precatória - Devolução](https://gesprijud.tjpr.jus.br/documents/52127994/69894953/14.201+COMUNICA%C3%87%C3%83O+PROJUDI+-+Precat%C3%B3ria+-+Devolu%C3%A7%C3%A3o.docx/ce6db2cb-100c-40d3-c8f2-767e8627adfc) | ✔ | ✔ | ✔ | Servidor |  |
| 14.202 | [COMUNICAÇÃO PROJUDI - Precatória - Presta informações](https://gesprijud.tjpr.jus.br/documents/52127994/69894953/14.202+COMUNICA%C3%87%C3%83O+PROJUDI+-+Precat%C3%B3ria+-+Presta+informa%C3%A7%C3%B5es.docx/16c4684e-665a-eda3-4d5c-56be1d33cd7d) | ✔ | ✔ | ✔ | Servidor |  |
| 14.203 | [COMUNICAÇÃO PROJUDI - Precatória - Solicita Cumprimento - Decurso Prazo](https://gesprijud.tjpr.jus.br/documents/52127994/69894953/14.203+COMUNICA%C3%87%C3%83O+PROJUDI+-+Precat%C3%B3ria+-+Solicita+Cumprimento+-+Decurso+Prazo.docx/ec45ab7e-52ac-a1dd-b1a2-ce683bd2fe63) | ✔ | ✔ | ✔ | Servidor |  |

### 15. Requerimentos

- **Tipo de cumprimento (PROJUDI):** --
- **Tipo de documento:** Requerimento Diligências
- **Texto integral:** [modelos/15-requerimentos.md](modelos/15-requerimentos.md)

| Código | Modelo | JEC | JEFP | JECrim | Assinatura | Obs. |
|---|---|:-:|:-:|:-:|---|---|
| 15.200 | [REQUERIMENTO - Genérico - RECLAMANTE](https://gesprijud.tjpr.jus.br/documents/52127994/69894957/15.200+REQUERIMENTO+-+Gen%C3%A9rico+-+RECLAMANTE.docx/e65975cd-2bc6-9c20-25c6-fbe33c6de33e) | ✔ | ✔ |  | — |  |
| 15.201 | [REQUERIMENTO - Genérico - RECLAMADO](https://gesprijud.tjpr.jus.br/documents/52127994/69894957/15.201+REQUERIMENTO+-+Gen%C3%A9rico+-+RECLAMADO.docx/2d4b0793-fe0f-e23f-3c4b-172b783b6a58) | ✔ | ✔ |  | — |  |

### 16. Pedido Inicial (não disponível no sistema Projudi)

- **Tipo de cumprimento (PROJUDI):** --
- **Tipo de documento:** --
- **Texto integral:** [modelos/16-pedido-inicial.md](modelos/16-pedido-inicial.md)

| Código | Modelo | JEC | JEFP | JECrim | Assinatura | Obs. |
|---|---|:-:|:-:|:-:|---|---|
| 16.200 | [PEDIDO INICIAL - Genérico - reduzido a termo](https://gesprijud.tjpr.jus.br/documents/52127994/69894960/16.200+PEDIDO+INICIAL+-+Gen%C3%A9rico+-+reduzido+a+termo.docx/74e988d1-c4df-2bbe-ad8e-2e8e92cdd387) | ✔ |  |  | — |  |
| 16.201 | [PEDIDO INICIAL - Genérico - Preenchido pela parte](https://gesprijud.tjpr.jus.br/documents/52127994/69894960/16.201+PEDIDO+INICIAL+-+Gen%C3%A9rico+-+Preenchido+pela+parte.doc/cef6872b-9d4d-b931-59da-49303f1fa649) | ✔ |  |  | — |  |
| — | [Declaração de Residência](https://gesprijud.tjpr.jus.br/documents/52127994/69894960/Declara%C3%A7%C3%A3o+de+Resid%C3%AAncia.docx/cf84c94a-a5f9-fc92-94cc-cb6d487606fb) | ✔ |  |  | — |  |
