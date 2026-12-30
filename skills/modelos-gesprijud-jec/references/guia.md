# Guia dos modelos GESPRIJUD — Juizado Especial Cível

Análise dos 189 arquivos do quadro "Juizado Especial Cível" do GESPRIJUD/TJPR
(https://gesprijud.tjpr.jus.br/quadros-de-modelos-projudi-juizados), coleta em 30/12/2026.

## Sumário
1. Como a numeração funciona
2. Qual modelo usar — tabela de decisão por ato
3. Fluxos em que os modelos se encadeiam
4. Prazos e advertências que os modelos fixam
5. Anatomia dos modelos (estrutura, quem assina, variáveis, preenchimento manual)
6. Pontos de atenção encontrados nos arquivos de consulta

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

**Cartas precatórias (04):** urgência → prioridades da parte → tipo de cumprimento → número do
cumprimento e prazo → DEPRECANTE → DEPRECADO (preencher cidade/estado à mão) → ORIGEM →
"Referente ao(à)…" → "OBJETO: PROCEDER à: 1. CITAÇÃO/INTIMAÇÃO… 2. ADVERTÊNCIA…" → solicitação de
contatos eletrônicos (telefone, WhatsApp, e-mail) → instrução ao oficial para perguntar por outros
endereços → assinatura do juiz → observação com `$chaveAcessoProcesso` → blocos de endereço e dúvidas.
Havendo audiência virtual, o oficial deve **indagar se a parte tem estrutura técnica** e marcar
"PODERÁ PARTICIPAR DA AUDIÊNCIA VIRTUAL: ( ) SIM ( ) NÃO"; se não tiver, a secretaria deprecada
orienta sobre sala equipada.

**Mandados (07):** tipo do mandado → urgência → prioridades → tipo e natureza do cumprimento →
número/prazo → "O(A) Juiz(a) de Direito …, referente ao(à) … MANDA ao(à) Sr(a). Oficial(a) de
Justiça que proceda à: …" → mesmos itens da precatória → solicitação de contatos e instrução ao
oficial → blocos de endereço e dúvidas → assinatura → observação sobre a chave de validação.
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
No título, o sufixo **"(Juiz)"** indica ofício assinado pelo magistrado — com uma exceção no arquivo de consulta: o 08.214 tem "(Juiz)" no título, mas traz a assinatura do servidor por ordem.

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
| 08.214 | Título com "(Juiz)", mas o texto usa a assinatura do servidor por ordem do juiz |
| 08.216, 08.217.000 | Endereçados ao Gerente da CEF, mas com vocativo "Senhor(a) Juiz(a)" |
| 08.230.001 | Requisição de testemunha em modelo cível fundamentada no art. 221, § 3º, do CPP |
| 13.205 | Negativa por WhatsApp, opção (iii), fala em "endereço de e-mail" |
| 13.207 | Contato por telefone descrito como "CITAÇÃO / INTIMAÇÃO / NOTIFICAÇÃO ELETRÔNICA" |
| 13.211 | Começa por "Ante o exposto acima" — pressupõe a 13.210 logo antes |
| 13.221 × 13.222 | Textos idênticos; a versão "Processo de Conhecimento" também fala em "parte exequente" |
| 02.202.001 | O arquivo baixado chama-se "02.202 … TESTEMUNHA", mas o conteúdo é o do reclamado |
