# 13. Certidão — modelos GESPRIJUD (Juizado Especial Cível)

- Tipo de cumprimento (PROJUDI): Certidão, Certidão de Crédito Judicial, Certidão de Dívida, Certidão de Honorários, Certidão Explicativa
- Tipo de documento: Certidão
- Fonte: https://gesprijud.tjpr.jus.br/quadros-de-modelos-projudi-juizados (coleta em 30/12/2026)
- Texto extraído dos arquivos .docx de consulta. `[cel]` marca conteúdo de célula de tabela; ` / ` separa parágrafos dentro da célula.
- A expedição real deve usar o modelo de mesmo nome no PROJUDI, que pode estar mais atualizado.

---

## TEMPLATE TEMPLATE - CERTIDÃO

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894936/TEMPLATE+-+CERTID%C3%83O.docx/e4b17aa6-fde9-f139-5c23-77c42076a25a

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CERTIDÃO
Certifico que, XXX
Era o que tinha a certificar.
$assinaturaUsuarioLogado2
```

---

## 13.200 CERTIDÃO EXPLICATIVA

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.200+CERTID%C3%83O+EXPLICATIVA.docx/99df620a-2399-926f-be89-ff1e3c6982b5

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CERTIDÃO EXPLICATIVA
$cumprimentoNumero
Certifico que consta nos registros deste Juízo $vara.getDescricao(), em relação ao processo abaixo relacionado:
[cel] Número do Processo
[cel] $numeroUnicoFormatado
[cel] Classe Processual
[cel] $!autos.getClasseProcessual().getDescricao()
[cel] Assunto Principal
[cel] $!autos.getAssuntoPrincipal().getDescricao()
[cel] Autor(es)
[cel] $partesPoloAtivo
[cel] Réu(s)
[cel] $partesPoloPassivo
[cel] Data da Autuação
[cel] $dataAutuacao
[cel] Valor da Causa
[cel] $valorAcao
O processo supracitado tem por objeto xxxxxx.
(***DESCREVER OS ATOS PRINCIPAIS E FASES DO PROCESSO***)
Certifico, ainda, que no movimento xx (de XX/XX/20XX) dos autos xxxxx
(***DESCREVER A FASE ATUAL E ÚLTIMO ANDAMENTO***)
Certifico, finalmente, que o processo atualmente encontra-se xxxx.
Era o que tinha a certificar.
$assinaturaUsuarioLogado2
OBSERVAÇÃO: O processo tramita eletronicamente no sistema Projudi no endereço https://projudi.tjpr.jus.br/projudi/. O acesso ao conteúdo do processo, dependendo do seu nível de sigilo, poderá ser realizado por meio de chave de acesso ou de perfil e senha de acesso pessoal, devendo ser solicitada à Secretaria do Juizado.
```

---

## 13.201 CERTIDÃO DE HONORÁRIOS - Dativo

*Marcação no quadro: Atualizado em 21/02/2025*

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.201+CERTID%C3%83O+DE+HONOR%C3%81RIOS+-+Dativo.docx/01ca8104-648d-73b3-107e-47b9362756a8

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CERTIDÃO DE HONORÁRIOS
$cumprimentoNumero
Certifico que no processo abaixo mencionado foram arbitrados honorários advocatícios, de titularidade do(a) advogado(a) indicado(a), em razão da nomeação judicial para atuar nos interesses do(a) assistido(a), nos seguintes termos:
[cel] Número do Processo
[cel] $numeroUnicoFormatado
[cel] Classe Processual
[cel] $!autos.getClasseProcessual().getDescricao()
[cel] Assunto Principal
[cel] $!autos.getAssuntoPrincipal().getDescricao()
[cel] Autor(es)
[cel] $partesPoloAtivo
[cel] Réu(s)
[cel] $partesPoloPassivo
[cel] Comarca
[cel] $vara.getCidade()
[cel] Vara
[cel] $vara.getDescricao()
[cel] Data da Autuação
[cel] $dataAutuacao
[cel] Trânsito em julgado
[cel] $autosDataTransitoJulgado
[cel] Nome do(a) advogado(a) e número da OAB
[cel] $descricoesAdvogadosParteComNomeParte [***ESCOLHER O(A) ADVOGADO(A) QUE REPRESENTA A PARTE ASSISTIDA***]
[cel] Data da publicação da decisão judicial de arbitramento de honorários
[cel] $parteSentenciadaDataPublicacaoSentenca
[cel] Valor dos honorários arbitrados
[cel] R$ X.XXX,XX (valor por extenso)
Certifico, ainda, que não foi expedida certidão anterior nos autos para a mesma finalidade, e que não consta no processo comprovante de pagamento dos honorários arbitrados no respectivo processo.
O pagamento administrativo deverá ser solicitado junto à Procuradoria-Geral do Estado do Paraná, no endereço http://sistemas.oabpr.org.br/pge/, assim como cadastrados os dados bancários para depósito dos valores.
$localDataPorExtenso
$assinaturaJuizDireito2
OU
$assinaturaUsuarioLogado2
```

---

## 13.202 CERTIDÃO - Comunicação em Secretaria

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.202+CERTID%C3%83O+-+Comunica%C3%A7%C3%A3o+em+Secretaria.docx/8740b53d-2f48-053e-cabb-5f5b8553890e

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CERTIDÃO POSITIVA DE COMUNICAÇÃO PESSOAL
INTIMAÇÃO PRESENCIAL EM SECRETARIA
Certifico que, nesta data e no local de endereço deste Juízo, o(a) $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos compareceu presencialmente nesta Secretaria e, em cumprimento ao determinado nos autos em epígrafe, procedi à sua INTIMAÇÃO para [ ***escolher o conteúdo da intimação*** ]
i) tomar ciência do conteúdo do(a) despacho/decisão/sentença de movimento XX e, caso seja de seu interesse, do prazo de XX (xxxx) dias, a contar da data de recebimento desta intimação, para manifestar-se, por meio de advogado(a).
ii) participar da $audienciaTipo designada, na data e hora $audienciaDataHora e na modalidade $audienciaModalidade, bem como sobre consequências de sua ausência ao ato e as demais informações pertinentes para instruir a participação na referida audiência.
iii) [***descrever outra finalidade da intimação***].
Certifico que durante o ato procedi à entrega da contrafé (cópia do documento contendo a chave de acesso ao documento/processo e orientações sobre sua forma de acesso por meio do sistema Projudi), a comunicação das demais informações necessárias ao ato e advertências pertinentes.
O(A) destinatário(a) aceitou a contrafé e exarou a sua nota de ciente. / O(A) destinatário(a) negou o recebimento da contrafé e a opor a sua nota de ciente.
Era o que tinha a certificar.
$assinaturaUsuarioLogado2
(assinado eletronicamente)
________________________________________________________________________________________
$parteSelecionadaDocumentos
```

---

## 13.203 CERTIDÃO - Comunicação por E-mail - NEGATIVA

*Marcação no quadro: Atualizado em 16/10/2026*

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.203+CERTID%C3%83O+-+Comunica%C3%A7%C3%A3o+por+E-mail+-+NEGATIVA.docx/e36cafcf-fa53-483c-1ef8-6712b164b15a

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CERTIDÃO NEGATIVA DE COMUNICAÇÃO PESSOAL POR MEIO ELETRÔNICO
COMUNICAÇÃO POR E-MAIL
Certifico que, nesta data, em cumprimento ao Mandado nº XXXXX, determinado nos autos em epígrafe, não logrei êxito em efetuar a CITAÇÃO / INTIMAÇÃO / NOTIFICAÇÃO ELETRÔNICA da parte $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos, por meio de e-mail ao endereço eletrônico $parteSelecionadaEmail, pelo(s) motivo(s) abaixo descrito(s), razão pela qual restituo o expediente: [ *** ESCOLHER DENTRE AS OPÇÕES ABAIXO ***]
(i) Ausência de resposta após contato inicial e reiteração: o primeiro contato foi realizado em [data], às [hora], sendo concedido o prazo de 24 (vinte e quatro) horas para resposta; a reiteração ocorreu em [data], às [hora], com concessão de igual prazo; decorrido o período sem qualquer manifestação do(a) destinatário(a), conforme captura(s) de tela(s) abaixo que afere(m) a impossibilidade da confirmação necessária: [especificar os dias e horários de envio das mensagens ou anexar captura de tela em que essas informações possam ser aferidas. Expor outras informações que reputar pertinentes].
(ii) Ausência de confirmação da identidade do(a) destinatário(a): embora tenha havido contato, não foi possível confirmar a identidade do(a) interlocutor(a), nos termos da legislação vigente, conforme captura(s) de tela(s) abaixo: [especificar os dias e horários de envio das mensagens ou anexar captura de tela em que essas informações possam ser aferidas. Expor outras informações que reputar pertinentes].
(iii) O meio de contato não pertence ao(à) destinatário(a): o(a) proprietário(a) do endereço de e-mail informou não ser o(a) destinatário(a) do ato, conforme captura(s) de tela(s) abaixo: [anexar captura de tela em que o proprietário da conta presta a informação. Expor outras informações que reputar pertinentes].
(iv) Problemas técnicos de [falhas no envio da comunicação, entre outros]. [Expor outras informações que reputar pertinentes].
(v) Endereço físico incompatível com o domicílio real do(a) destinatário(a): verificou-se, no curso da tentativa de cumprimento eletrônico ou por outro elemento constante dos autos, que o endereço físico indicado no mandado não corresponde a domicílio real do(a) destinatário(a), [especificar o elemento que evidencia a incompatibilidade, tais como informação prestada pelo(a) próprio(a) destinatário(a) ou por terceiro(a) durante a tentativa de contato, captura(s) de tela ou outro documento pertinente]. Nos termos da legislação vigente, fica dispensada a redistribuição do mandado à Central de Mandados para cumprimento pela via tradicional, razão pela qual restituo o expediente à unidade de origem.
Era o que tinha a certificar.
$assinaturaUsuarioLogado2
```

---

## 13.204 CERTIDÃO - Comunicação por E-mail - POSITIVA

*Marcação no quadro: Atualizado em 16/10/2026*

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.204+CERTID%C3%83O+-+Comunica%C3%A7%C3%A3o+por+E-mail+-+POSITIVA.docx/ebff8b63-777d-263e-3aa9-31c0b23fadde

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CERTIDÃO POSITIVA DE COMUNICAÇÃO PESSOAL POR MEIO ELETRÔNICO
COMUNICAÇÃO POR E-MAIL
Certifico que, nesta data, em cumprimento ao Mandado nº XXXXX, determinado nos autos em epígrafe, contatei a parte $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos, e procedi à sua CITAÇÃO / INTIMAÇÃO / NOTIFICAÇÃO ELETRÔNICA, por meio de e-mail ao endereço eletrônico $parteSelecionadaEmail, para: [ ***ESCOLHER O CONTEÚDO DA COMUNICAÇÃO*** ]
(i) tomar ciência do conteúdo do(a) despacho/decisão/sentença de mov. XX e, caso seja de seu interesse, do prazo de XX (xxxxxx) dias, a contar do dia útil seguinte ao recebimento desta intimação, para manifestar-se, por meio de advogado(a).
(ii) participar da $audienciaTipo designada, na data e hora $audienciaDataHora e na modalidade $audienciaModalidade, bem como sobre consequências de sua ausência ao ato, conforme as demais instruções enviadas em conjunto com as informações necessárias.
(iii) [Descrever outra finalidade da intimação].
Certifico que, para fins de confirmação inequívoca da identidade do(a) destinatário(a), nos termos da legislação vigente, foram solicitados nome completo, data de nascimento e número de documento oficial de identificação, tendo sido também [realizada sessão de videoconferência / solicitado o envio de imagem de documento oficial com foto], e que o(a) interlocutor(a) confirmou, por meio de mensagem de texto/voz/vídeo, ser o(a) devido(a) destinatário(a) da comunicação pessoal, identificando-se como [nome completo], portador(a) do [tipo de documento] nº [número], nascido(a) em [data de nascimento].
Certifico que foram encaminhadas as informações necessárias e a chave de acesso ao documento/processo, orientando o(a) destinatário(a) sobre o acesso ao seu conteúdo por meio do Sistema Projudi, e cientificando-o(a) sobre a via de acesso para confirmação da autenticidade da comunicação.
Certifico que o cumprimento do ato pode ser comprovado documentalmente, conforme captura(s) de tela(s) abaixo e/ou arquivo(s) de áudio ou vídeo anexo(s): [inserir reprodução da conversa, arquivos, imagens e, quando fornecida pelo interlocutor, cópia do documento de identificação, que possibilitem a comprovação documental de que o(a) destinatário(a) foi inequivocamente identificado(a), tomou conhecimento do teor da comunicação, recebeu a chave de acesso e foi cientificado(a) sobre o meio de consulta ao conteúdo do documento/processo pertinentes ao ato]
Era o que tinha a certificar.
$assinaturaUsuarioLogado2
```

---

## 13.205 CERTIDÃO - Comunicação por WhatsApp - NEGATIVA

*Marcação no quadro: Atualizado em 16/10/2026*

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.205+CERTID%C3%83O+-+Comunica%C3%A7%C3%A3o+por+WhatsApp+-+NEGATIVA.docx/8a7594e5-e012-4ff3-e6a5-20e16be4aab4

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CERTIDÃO NEGATIVA DE COMUNICAÇÃO PESSOAL POR MEIO ELETRÔNICO
COMUNICAÇÃO POR WHATSAPP
Certifico que, nesta data, em cumprimento ao Mandado nº XXXXX, determinado nos autos em epígrafe, não logrei êxito em efetuar a CITAÇÃO / INTIMAÇÃO / NOTIFICAÇÃO ELETRÔNICA da parte $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos, por meio de aplicativo de mensagens multiplataforma Whatsapp ao número de telefone $parteSelecionadaTelefone, pelo(s) motivo(s) abaixo descrito(s), razão pela qual restituo o expediente: [ *** ESCOLHER DENTRE AS OPÇÕES ABAIXO ***]
(i) Ausência de resposta após contato inicial e reiteração: o primeiro contato foi realizado em [data], às [hora], sendo concedido o prazo de 24 (vinte e quatro) horas para resposta; a reiteração ocorreu em [data], às [hora], com concessão de igual prazo; decorrido o período sem qualquer manifestação do(a) destinatário(a), conforme captura(s) de tela(s) abaixo que afere(m) a impossibilidade da confirmação necessária: [especificar os dias e horários de envio das mensagens ou anexar captura de tela em que essas informações possam ser aferidas. Expor outras informações que reputar pertinentes].
(ii) Ausência de confirmação da identidade do(a) destinatário(a): embora tenha havido contato, não foi possível confirmar a identidade do(a) interlocutor(a), nos termos da legislação vigente, conforme captura(s) de tela(s) abaixo: [especificar os dias e horários de envio das mensagens ou anexar captura de tela em que essas informações possam ser aferidas. Expor outras informações que reputar pertinentes].
(iii) O meio de contato não pertence ao(à) destinatário(a): o(a) proprietário(a) do endereço de e-mail informou não ser o(a) destinatário(a) do ato, conforme captura(s) de tela(s) abaixo: [anexar captura de tela em que o proprietário da conta presta a informação. Expor outras informações que reputar pertinentes].
(iv) Problemas técnicos de [falhas no envio da comunicação, entre outros]. [Expor outras informações que reputar pertinentes].
(v) Endereço físico incompatível com o domicílio real do(a) destinatário(a): verificou-se, no curso da tentativa de cumprimento eletrônico ou por outro elemento constante dos autos, que o endereço físico indicado no mandado não corresponde a domicílio real do(a) destinatário(a), [especificar o elemento que evidencia a incompatibilidade, tais como informação prestada pelo(a) próprio(a) destinatário(a) ou por terceiro(a) durante a tentativa de contato, captura(s) de tela ou outro documento pertinente]. Nos termos da legislação vigente, fica dispensada a redistribuição do mandado à Central de Mandados para cumprimento pela via tradicional, razão pela qual restituo o expediente à unidade de origem.
Era o que tinha a certificar.
$assinaturaUsuarioLogado2
```

---

## 13.206 CERTIDÃO - Comunicação por WhatsApp - POSITIVA

*Marcação no quadro: Atualizado em 16/10/2026*

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.206+CERTID%C3%83O+-+Comunica%C3%A7%C3%A3o+por+WhatsApp+-+POSITIVA.docx/0270f34d-7e5e-5530-e640-d521443965ff

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CERTIDÃO POSITIVA DE COMUNICAÇÃO PESSOAL POR MEIO ELETRÔNICO
COMUNICAÇÃO POR WHATSAPP
Certifico que, nesta data, em cumprimento ao Mandado nº XXXXX, ao determinado nos autos em epígrafe, contatei a parte $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos, e procedi à sua CITAÇÃO / INTIMAÇÃO / NOTIFICAÇÃO ELETRÔNICA, por meio de aplicativo de mensagens multiplataforma Whatsapp ao número de telefone $parteSelecionadaTelefone, para: [ ***ESCOLHER O CONTEÚDO DA COMUNICAÇÃO*** ]
(i) tomar ciência do conteúdo do(a) despacho/decisão/sentença de mov. XX e, caso seja de seu interesse, do prazo de XX (xxxxxx) dias, a contar do dia útil seguinte ao recebimento desta intimação, para manifestar-se, por meio de advogado(a).
(ii) participar da $audienciaTipo designada, na data e hora $audienciaDataHora e na modalidade $audienciaModalidade, bem como sobre consequências de sua ausência ao ato, conforme as demais instruções enviadas em conjunto com as informações necessárias.
(iii) [Descrever outra finalidade da intimação].
Certifico que, para fins de confirmação inequívoca da identidade do(a) destinatário(a), nos termos da legislação vigente, foram solicitados nome completo, data de nascimento e número de documento oficial de identificação, tendo sido também [realizada sessão de videoconferência / solicitado o envio de imagem de documento oficial com foto], e que o(a) interlocutor(a) confirmou, por meio de mensagem de texto/voz/vídeo, ser o(a) devido(a) destinatário(a) da comunicação pessoal, identificando-se como [nome completo], portador(a) do [tipo de documento] nº [número], nascido(a) em [data de nascimento].
Certifico que foram encaminhadas as informações necessárias e a chave de acesso ao documento/processo, orientando o(a) destinatário(a) sobre o acesso ao seu conteúdo por meio do Sistema Projudi, e cientificando-o(a) sobre a via de acesso para confirmação da autenticidade da comunicação.
Certifico que o cumprimento do ato pode ser comprovado documentalmente, conforme captura(s) de tela(s) abaixo e/ou arquivo(s) de áudio ou vídeo anexo(s): [inserir reprodução da conversa, arquivos, imagens e, quando fornecida pelo interlocutor, cópia do documento de identificação, que possibilitem a comprovação documental de que o(a) destinatário(a) foi inequivocamente identificado(a), tomou conhecimento do teor da comunicação, recebeu a chave de acesso e foi cientificado(a) sobre o meio de consulta ao conteúdo do documento/processo pertinentes ao ato]
Era o que tinha a certificar.
$assinaturaUsuarioLogado2
```

---

## 13.207 CERTIDÃO - Comunicação por telefone - POSITIVA

*Marcação no quadro: Atualizado em 16/10/2026*

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.207+CERTID%C3%83O+-+Comunica%C3%A7%C3%A3o+por+telefone+-+POSITIVA.docx/094abdcf-a48b-24e1-b6d1-9ffcdac2c14f

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CERTIDÃO POSITIVA DE COMUNICAÇÃO PESSOAL
COMUNICAÇÃO POR TELEFONE
Certifico que, nesta data, em cumprimento ao Mandado nº XXXXX, ao determinado nos autos em epígrafe, contatei a parte $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos, e procedi à sua CITAÇÃO / INTIMAÇÃO / NOTIFICAÇÃO ELETRÔNICA, por meio de contato telefônico por voz ao número de telefone $parteSelecionadaTelefone, para: [ ***ESCOLHER O CONTEÚDO DA COMUNICAÇÃO*** ]
(i) tomar ciência do conteúdo do(a) despacho/decisão/sentença de mov. XX e, caso seja de seu interesse, do prazo de XX (xxxxxx) dias, a contar do dia útil seguinte ao recebimento desta intimação, para manifestar-se, por meio de advogado(a).
(ii) participar da $audienciaTipo designada, na data e hora $audienciaDataHora e na modalidade $audienciaModalidade, bem como sobre consequências de sua ausência ao ato, conforme as demais instruções enviadas em conjunto com as informações necessárias.
(iii) [Descrever outra finalidade da intimação].
Certifico que, para fins de confirmação inequívoca da identidade do(a) destinatário(a), nos termos da legislação vigente, foram solicitados nome completo, data de nascimento e número de documento oficial de identificação, tendo sido também [realizada sessão de videoconferência / solicitado o envio de imagem de documento oficial com foto], e que o(a) interlocutor(a) confirmou, por meio de mensagem de texto/voz/vídeo, ser o(a) devido(a) destinatário(a) da comunicação pessoal, identificando-se como [nome completo], portador(a) do [tipo de documento] nº [número], nascido(a) em [data de nascimento].
Certifico que foram encaminhadas as informações necessárias e a chave de acesso ao documento/processo, orientando o(a) destinatário(a) sobre o acesso ao seu conteúdo por meio do Sistema Projudi, e cientificando-o(a) sobre a via de acesso para confirmação da autenticidade da comunicação.
Certifico que o cumprimento do ato pode ser comprovado documentalmente, conforme captura(s) de tela(s) abaixo e/ou arquivo(s) de áudio ou vídeo anexo(s): [inserir reprodução da conversa, arquivos, imagens e, quando fornecida pelo interlocutor, cópia do documento de identificação, que possibilitem a comprovação documental de que o(a) destinatário(a) foi inequivocamente identificado(a), tomou conhecimento do teor da comunicação, recebeu a chave de acesso e foi cientificado(a) sobre o meio de consulta ao conteúdo do documento/processo pertinentes ao ato]
Era o que tinha a certificar.
$assinaturaUsuarioLogado2
```

---

## 13.208 CERTIDÃO - Cobrança devolução de autos - JUIZ LEIGO

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.208+CERTID%C3%83O+-+Cobran%C3%A7a+devolu%C3%A7%C3%A3o+de+autos+-+JUIZ+LEIGO.docx/b0d27fc7-0e4d-090d-707b-acd879326ef0

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CERTIDÃO
Certifico que, em consulta ao Sistema Projudi, foi verificado que estão com a(o) Juiz(a) Leigo(a) para projeto de sentença os seguintes processos em atraso:
1. XXXXXXXXX-XX.XXXX.XX;
2. .....
Certifico, ainda, que foi realizada a intimação para a devolução dos referidos processos no prazo de 10 (dez) dias, ou então justificasse a impossibilidade de fazê-lo.
Era o que tinha a certificar.
$assinaturaUsuarioLogado2
```

---

## 13.209 CERTIDÃO - Cobrança ao Oficial de Justiça

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.209+CERTID%C3%83O+-+Cobran%C3%A7a+ao+Oficial+de+Justi%C3%A7a.docx/6b43ee1d-a158-9f15-e743-44ba391859ee

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CERTIDÃO
Certifico que o mandado expedido nestes autos encontra-se para cumprimento há mais de 15 (quinze) dias, razão pela qual, em atendimento ao art. 294 do Código de Normas do Foro Judicial do TJPR (Provimento nº 316/2022), foi realizada a intimação do(a) Sr.(a). Oficial(a) de Justiça para devolução, no prazo de 24 (vinte e quatro) horas.
Era o que tinha a certificar.
$assinaturaUsuarioLogado2
```

---

## 13.210 CERTIDÃO - Suspeita de Prevenção

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.210+CERTID%C3%83O+-+Suspeita+de+Preven%C3%A7%C3%A3o.docx/84a7b5dc-1b5e-30ea-e35e-640ab9e644c1

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CERTIDÃO
SUSPEITA DE PREVENÇÃO
Certifico que, em análise ao(s) processo(s) indicado(s) como suspeito(s) de prevenção no Sistema Projudi, foi constatada a existência de outra demanda e, salvo melhor juízo, envolvendo as mesmas partes e o mesmo pedido:
1. nº xxxxxxxxx, em trâmite perante (vara);
2. ....
Era o que tinha a certificar.
$assinaturaUsuarioLogado2
```

---

## 13.211 CERTIDÃO - Retirada de pauta - Suspeita de Prevenção

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.211+CERTID%C3%83O+-+Retirada+de+Pauta+-+Suspeita+de+Preven%C3%A7%C3%A3o.docx/3125afa1-ddd8-2076-f452-0c72b57864a7

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CERTIDÃO
SUSPEITA DE PREVENÇÃO e RETIRADA DE PAUTA
Ante o exposto acima, o presente feito foi retirado da pauta de audiências e encaminhado à conclusão para apreciação.
Era o que tinha a certificar.
$assinaturaUsuarioLogado2
```

---

## 13.212 CERTIDÃO - Retirada de pauta - Negativa de citação

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.212+CERTID%C3%83O+-+Retirada+de+pauta+-+Negativa+de+cita%C3%A7%C3%A3o.docx/8137dd81-d2ea-cdd4-e6d4-83f2db39ca84

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CERTIDÃO
RETIRADA DE PAUTA por CITAÇÃO NEGATIVA
Certifico que, ante o retorno negativo da citação da parte requerida, e não havendo tempo hábil para novas diligências, retirei os autos da pauta de audiência.
Era o que tinha a certificar.
$assinaturaUsuarioLogado2
```

---

## 13.213 CERTIDÃO - Retirada de pauta - Declínio de competência e Redistribuição

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.213+CERTID%C3%83O+-+Retirada+de+pauta+-+Decl%C3%ADnio+de+compet%C3%AAncia+e+Redistribui%C3%A7%C3%A3o.docx/fdf181c1-ffa4-b1f3-f70b-afb21c939565

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CERTIDÃO
RETIRADA DE PAUTA por DECLÍNIO DE COMPETÊNCIA
Certifico que, ante o declínio de competência, retirei os autos da pauta de audiência e encaminhei ao Distribuidor para redistribuição.
Era o que tinha a certificar.
$assinaturaUsuarioLogado2
```

---

## 13.214 CERTIDÃO - Retirada de pauta - Magistrado

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.214+CERTID%C3%83O+-+Retirada+de+pauta+-+Magistrado.docx/c2a32e3c-94b1-5f0f-4f09-22079a71d3c7

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CERTIDÃO
RETIRADA DE PAUTA
Certifico que, em cumprimento à determinação do(a) Magistrado(a), retirei os autos da pauta de audiência.
Era o que tinha a certificar.
$assinaturaUsuarioLogado2
```

---

## 13.215 CERTIDÃO - Redesignação de audiência - Suspensão de expediente

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.215+CERTID%C3%83O+-+Redesigna%C3%A7%C3%A3o+de+audi%C3%AAncia+-+Suspens%C3%A3o+de+expediente.docx/39299138-9829-3388-7ec9-317c18dcbbf2

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CERTIDÃO
REDESIGNAÇÃO DE AUDIÊNCIA
Certifico que a audiência foi redesignada, em razão do Decreto Judiciário nº XXXX/XX, o qual suspende o expediente em todas as repartições judiciárias do Estado.
Era o que tinha a certificar.
$assinaturaUsuarioLogado2
```

---

## 13.216 CERTIDÃO - Recebimento pela Secretaria - Bem ou Objeto

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.216+CERTID%C3%83O+-+Recebimento+pela+Secretaria+-+Bem+ou+Objeto.docx/2050c8d5-d5cc-1853-937f-a4d04acbe83a

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CERTIDÃO
Certifico que, nesta data e em cumprimento ao determinado nos autos, foi recebido em Secretaria o seguinte bem/objeto, o(a) qual encontra-se arquivado em local próprio e à disposição do Juízo:
[***descrição do bem/objeto***].
Era o que tinha a certificar.
$assinaturaUsuarioLogado2
```

---

## 13.217 CERTIDÃO - Tempestividade e Preparo Recursal

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.217+CERTID%C3%83O+-+Tempestividade+e+Preparo+Recursal.docx/4dbf565c-e35f-8def-8cd4-884dd49d04ef

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CERTIDÃO DE TEMPESTIVIDADE E PREPARO RECURSAL
$cumprimentoNumero
Certifico que, em conformidade com o art. 481 do Código de Normas do Foro Judicial do TJPR (Provimento nº 316/2022):
1. O início do prazo recursal se deu em XX/XX/20XX, tendo como termo final a data de XX/XX/20XX, razão pela qual o recurso inominado de mov. XX é tempestivo / intempestivo;
2. O preparo foi realizado integralmente, tendo sido recolhido o valor de R$ XX,XX (valor por extenso), conforme guia de recolhimento de custas vinculada.
Era o que tinha a certificar.
$assinaturaUsuarioLogado2
```

---

## 13.218 CERTIDÃO - Tempestividade e Preparo Recursal - Pedido JUSTIÇA GRATUITA

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.218+CERTID%C3%83O+-+Tempestividade+e+Preparo+Recursal+-+Pedido+JUSTI%C3%87A+GRATUITA.docx/6f452677-0ec0-96b6-dddc-d845a0f5eaea

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CERTIDÃO DE TEMPESTIVIDADE E PREPARO RECURSAL –
PEDIDO DE ASSISTÊNCIA JUDICIÁRIA GRATUITA
$cumprimentoNumero
Certifico que, em conformidade com o art. 481 do Código de Normas do Foro Judicial do TJPR (Provimento nº 316/2022):
1. O início do prazo recursal se deu em XX/XX/20XX, tendo como termo final a data de XX/XX/20XX, razão pela qual o recurso inominado de mov. XX é tempestivo / intempestivo;
2. O preparo não foi realizado, haja vista o pedido de assistência judiciária gratuita.
Era o que tinha a certificar.
$assinaturaUsuarioLogado2
```

---

## 13.219 CERTIDÃO - Instruções para audiência virtual (parte com advogado)

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894936/13.219+CERTID%C3%83O+-+Instru%C3%A7%C3%B5es+para+audi%C3%AAncia+virtual+%28parte+com+advogado%29.docx/bd32c76b-a535-f302-3159-194950b82854

```text
$formatacaoModeloPadrao
$cabecalho
Autos nº $autos.getNumeroUnicoFormatado()
$audienciaTipo - Data e Hora: $audienciaDataHora - Modalidade: $audienciaModalidade
INSTRUÇÕES PARA PARTICIPAÇÃO DE AUDIÊNCIA NA MODALIDADE VIRTUAL:
A Audiência Virtual será realizada em sala virtual por meio da internet pela plataforma Microsoft Teams.
[cel] 1. Dispositivos para acesso: / a) celular smartphone: instalar o aplicativo Microsoft Teams (não há necessidade de criação de conta); / Observação: Lembre-se de instalar o aplicativo com antecedência. Ele está disponível em sua loja de aplicativos (App Store ou Playstore) e poderá ser instalado gratuitamente. / b) computador em navegador da internet. / Para mais informações, acesse os vídeos instrutivos nos links https://youtu.be/WnqoRcZ_jHg e https://youtu.be/H9FhN10uuRw
[cel] 2. Formas de acesso à sala de Audiência Virtual (direcionamento automático à plataforma Microsoft Teams): / a) pelo endereço eletrônico https://projudi.tjpr.jus.br/projudi/, opção "Consulta por Chave de Validação", inserindo a "Chave da audiência/identificadora" $audienciaChave / b) por meio de link $audienciaLink / c) por meio de QR Code informado, apontando a câmera do celular para a figura ao lado.
[cel] $audienciaQRCode
[cel] 3. Orientações para a realização de Audiência Virtual: / a) Encontre um local silencioso para participar da audiência; / b) Esteja com um documento oficial de identificação com foto em mãos (RG, CNH, Passaporte, Carteira de Trabalho), o qual deverá ser apresentado durante a audiência; / c) Verifique se o celular smartphone ou computador utilizado possui conexão estável à internet e condições adequadas de tráfego de dados para garantia da qualidade de som e imagem; / d) Verifique se o dispositivo é equipado com câmera e microfone em devido funcionamento; / e) Entre no link de acesso com antecedência mínima de 15 (quinze) minutos; / f) Caso necessite que seja apresentado algum documento do processo durante a audiência, solicite ao(à) condutor(a) da audiência seu compartilhamento na tela; / g) Em caso de depoimento ou interrogatório, a pessoa questionada deverá estar sozinha no ambiente, exceto quando se tratar de menor de idade, o qual deverá estar acompanhado do representante legal.
[cel] 4. Acessando a sala de audiência virtual: / a) Ao realizar o acesso por uma das formas do item 2, você será direcionado(a) à audiência na plataforma Microsoft Teams, e será exibida a mensagem: “Deixamos as pessoas na reunião saberem que você está esperando”. Enquanto isso, você ficará aguardando em um lobby, que é como uma sala de espera. Os(as) organizadores(as) receberão uma mensagem de que você está à espera e, em momento oportuno, autorizarão sua entrada; / b) Caso você seja removido(a) da sala de audiência para oitiva da parte contraria, clique na opção “ingressar novamente” e aguarde ser aceito(a).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 13.221 CERTIDÃO - Averbação Premonitória - Execução de Título Extrajudicial ou Cumprimento de Sentença

*Marcação no quadro: Novo*

Arquivo: https://gesprijud.tjpr.jus.br/documents/d/gesprijud/13-221-certidao-averbacao-premonitoria-execucao-de-titulo-extrajudicial-ou-cumprimento-de-sentenca

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CERTIDÃO
PARA FINS DE AVERBAÇÃO PREMONITÓRIA
$cumprimentoNumero
Certifico, a pedido da parte interessada, com fundamento no art. 828 do Código de Processo Civil (CPC), que foi admitido(a) em XX/XX/XXXX pelo(a) Juiz(íza) de Direito $!autos.getJuizResponsavel().getNome() do(a) $vara.getDescricao() o(a) presente $!autos.getClasseProcessual().getDescricao() sob nº $autos.getNumeroUnicoFormatado(), ajuizado(a) por $partesPoloAtivo em face de $partesPoloPassivo com o valor de $processoCivelValorAcao.
Fica a parte exequente ciente de que deverá comunicar ao juízo as averbações efetivadas, no prazo de 10 (dez) dias de sua concretização (art. 828, § 1º, CPC).
Era o que tinha a certificar.
$assinaturaUsuarioLogado2
OBSERVAÇÃO: O processo tramita eletronicamente no sistema Projudi no endereço https://projudi.tjpr.jus.br/projudi/. O acesso ao conteúdo do processo, dependendo do seu nível de sigilo, poderá ser realizado por meio de chave de acesso ou de perfil e senha de acesso pessoal, devendo ser solicitada à Secretaria.
```

---

## 13.222 CERTIDÃO - Averbação Premonitória - Processo de Conhecimento

*Marcação no quadro: Novo*

Arquivo: https://gesprijud.tjpr.jus.br/documents/d/gesprijud/13-222-certidao-averbacao-premonitoria-processo-de-conhecimento

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CERTIDÃO
PARA FINS DE AVERBAÇÃO PREMONITÓRIA
$cumprimentoNumero
Certifico, a pedido da parte interessada, com fundamento no art. 828 do Código de Processo Civil (CPC), que foi admitido(a) em XX/XX/XXXX pelo(a) Juiz(íza) de Direito $!autos.getJuizResponsavel().getNome() do(a) $vara.getDescricao() o(a) presente $!autos.getClasseProcessual().getDescricao() sob nº $autos.getNumeroUnicoFormatado(), ajuizado(a) por $partesPoloAtivo em face de $partesPoloPassivo com o valor de $processoCivelValorAcao.
Fica a parte exequente ciente de que deverá comunicar ao juízo as averbações efetivadas, no prazo de 10 (dez) dias de sua concretização (art. 828, § 1º, CPC).
Era o que tinha a certificar.
$assinaturaUsuarioLogado2
OBSERVAÇÃO: O processo tramita eletronicamente no sistema Projudi no endereço https://projudi.tjpr.jus.br/projudi/. O acesso ao conteúdo do processo, dependendo do seu nível de sigilo, poderá ser realizado por meio de chave de acesso ou de perfil e senha de acesso pessoal, devendo ser solicitada à Secretaria.
```
