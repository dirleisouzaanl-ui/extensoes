# 02. Carta de Intimação — modelos GESPRIJUD (Juizado Especial da Fazenda Pública)

- Tipo de cumprimento (PROJUDI): Intimação (via postal)
- Tipo de documento: Intimação
- Fonte: https://gesprijud.tjpr.jus.br/quadros-de-modelos-projudi-juizados (coleta em 30/12/2026)
- Texto extraído dos arquivos .docx de consulta. `[cel]` marca conteúdo de célula de tabela; ` / ` separa parágrafos dentro da célula.
- A expedição real deve usar o modelo de mesmo nome no PROJUDI, que pode estar mais atualizado.

---

## TEMPLATE - CARTA - INTIMAÇÃO - JEFP

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69897645/TEMPLATE+-+CARTA+DE+INTIMA%C3%87%C3%83O+-+JEFP.docx/1e170d19-8d5e-75a1-6a31-bed30cf69e03

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $intimacao.getDescrevePrazo()#end
Destinatário(a): $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos
Por meio desta carta, fica:
1. INTIMADO(A) a: XXX
2. ADVERTIDO(A) de que XXX
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 02.270.001 CARTA - INTIMAÇÃO - Sentença - AUTOR VENCEDOR

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69897645/02.270+CARTA+-+INTIMA%C3%87%C3%83O+-+Cumprimento+da+Senten%C3%A7a+-+EXEQUENTE+-+FP.docx/eb0c36f4-0550-6bb9-fe5c-73f2743b40b5

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $intimacao.getDescrevePrazo()#end
Destinatário(a): $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos
Por meio desta carta, fica:
1. INTIMADO(A) sobre:
1.1. O conteúdo da sentença (em anexo) dada pelo(a) Juiz(a) no processo acima indicado;
1.2. A possibilidade de recorrer, no prazo de 10 (dez) dias úteis, a contar da data de recebimento desta intimação (Enunciado 13, Fonaje Cível), por meio de advogado(a) e efetuando o pagamento das custas recursais, exceto nos casos de Gratuidade da Justiça (arts. 41 e 42, Lei nº 9.099/1995; Lei nº 18.413/2014).
2. INTIMADO(A) de que o cumprimento da sentença apenas terá início após o trânsito em julgado da sentença (ou seja, quando não houver mais recurso pendente de julgamento e a sentença não puder mais ser alterada) e solicitação formal da parte autora vencedora.
2.1. Após o trânsito em julgado da sentença, o processo aguardará a manifestação sobre o interesse no início de sua execução pelo prazo de 30 (trinta) dias. Não havendo requerimento nesse prazo, o processo será arquivado, sendo possível o posterior desarquivamento caso haja manifestação do(a) credor(a) (art. 478, Código de Normas do Foro Judicial do TJPR – Provimento nº 316/2022).
3. ADVERTIDO(A) de que, em se tratando de condenação de pagar quantia certa, na solicitação de cumprimento de sentença:
3.1. Deverá solicitar a expedição da requisição de Obrigação de Pequeno Valor (OPV) ou Precatório, dependendo do valor da condenação individualizado por credor beneficiário e natureza;
3.2. Deverá instruir o requerimento com cálculo demonstrativo discriminado e atualizado do crédito, respeitados os índices estabelecidos em sentença, bem como especificados eventuais descontos obrigatórios (retenções de contribuição previdenciária e de imposto de renda) (art. 534, CPC);
3.3. Poderá renunciar ao crédito que exceder ao limite de pagamento por meio de OPV, de forma expressa, com a finalidade de enquadramento no limite da requisição de pequeno valor (art. 2º, § 1º, Decreto Judiciário nº 382/2020 do TJPR).
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 02.270.002 CARTA - INTIMAÇÃO - Solicitar cumprimento de sentença - AUTOR VENCEDOR

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69897645/02.270.002+CARTA+-+INTIMA%C3%87%C3%83O+-+Solicitar+cumprimento+de+senten%C3%A7a+-+AUTOR+VENCEDOR.docx/43bce595-83ce-001b-c075-2bb7a382dd21

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $intimacao.getDescrevePrazo()#end
Destinatário(a): $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos
Por meio desta carta, fica:
1. INTIMADO(A) de que o cumprimento da sentença apenas terá início mediante solicitação formal da parte autora vencedora.
1.1. Após o trânsito em julgado da sentença (ou seja, quando não houver mais recurso pendente de julgamento e a sentença não puder mais ser alterada), o processo aguardará a manifestação sobre o interesse no início da sua execução pelo prazo de 30 (trinta) dias. Não havendo requerimento nesse prazo, o processo será arquivado, sendo possível o posterior desarquivamento caso haja manifestação do(a) credor(a) (art. 478, Código de Normas do Foro Judicial do TJPR – Provimento nº 316/2022).
2. ADVERTIDO(A) de que, em se tratando de condenação de pagar quantia certa:
2.1. Deverá solicitar a expedição da requisição de Obrigação de Pequeno Valor (OPV) ou Precatório, dependendo do valor da condenação individualizado por credor beneficiário e natureza;
2.2. Deverá instruir o requerimento com cálculo demonstrativo discriminado e atualizado do crédito, respeitados os índices estabelecidos em sentença, bem como especificados eventuais descontos obrigatórios (retenções de contribuição previdenciária e de imposto de renda) (art. 534, CPC);
2.3. Poderá renunciar ao crédito que exceder ao limite de pagamento por meio de OPV, de forma expressa, com a finalidade de enquadramento no limite da requisição de pequeno valor (art. 2º, § 1º, Decreto Judiciário nº 382/2020 do TJPR).
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 02.270.003 CARTA - INTIMAÇÃO - Cumprimento de Sentença - Apresentação de cálculo - EXEQUENTE

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69897645/02.270.003+CARTA+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+Apresenta%C3%A7%C3%A3o+de+c%C3%A1lculo+-+EXEQUENTE.docx/5545c67a-dcec-d26e-e601-25bf2be2fb1f

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $intimacao.getDescrevePrazo()#end
Destinatário(a): $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos
Por meio desta carta, fica:
1. INTIMADO(A) a apresentar cálculo demonstrativo discriminado e atualizado do crédito (art. 2º, § 1º, Decreto Judiciário nº 382/2020 e art. 11, Decreto Judiciário nº 520/2020, ambos do TJPR), no prazo de 10 (dez) dias úteis, a contar da data do recebimento desta carta (Enunciado 13, Fonaje Cível).
1.1. O cálculo demonstrativo discriminado e atualizado do crédito deve ser elaborado respeitados os índices estabelecidos em sentença, bem como especificados eventuais descontos obrigatórios (retenções de contribuição previdenciária e de imposto de renda) (art. 534, CPC);
1.2. A expedição da requisição de pagamento será feita na forma de Obrigação de Pequeno Valor (OPV) ou Precatório, dependendo do valor da condenação individualizado por credor beneficiário e natureza;
1.3. Poderá renunciar ao crédito que exceder ao limite de pagamento por meio de Obrigação de Pequeno Valor (OPV), de forma expressa, com a finalidade de enquadramento no limite da requisição de pequeno valor.
2. ADVERTIDO(A) de que, caso não cumprida a intimação, o processo pode ser arquivado, sendo possível o posterior desarquivamento, mediante manifestação do(a) credor(a) (art. 478, Código de Normas do Foro Judicial do TJPR – Provimento nº 316/2022).
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 02.271.001 CARTA - INTIMAÇÃO - Cumprimento da Sentença - Impugnação - Pagar quantia certa - OPV - EXECUTADO

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69897645/02.271+CARTA+-+INTIMA%C3%87%C3%83O+-+Cumprimento+da+Senten%C3%A7a+-+EXECUTADO+-+FP.docx/8cde9be5-df72-ab88-a23e-b046faa6aa0d

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $intimacao.getDescrevePrazo()#end
Destinatário(a): $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos
Por meio desta carta, fica:
1. INTIMADO(A) para, querendo, impugnar a execução, no prazo de 30 (trinta) dias úteis e nos próprios autos (art. 3º, Decreto Judiciário nº 382/2020 do TJPR), a contar da data do recebimento desta intimação. (Enunciado 13, Fonaje Cível).
2. ADVERTIDO(A) de que:
2.1. Não impugnada a execução ou rejeitadas as arguições da parte executada, expedir-se-á requisição de Obrigação de Pequeno Valor (OPV);
2.2. Caso apresente impugnação à execução, deverá indicar os valores das retenções de contribuição previdenciária e de imposto de renda devidos em relação ao valor principal e, se for o caso, em relação aos honorários de sucumbência, sob pena de preclusão;
2.3. Caso alegue excesso de execução (parte exequente pleiteia quantia superior à resultante do título), caberá à parte executada declarar de imediato o valor que entende ser correto, sob pena de não conhecimento da arguição (art. 535, § 2º, CPC).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 02.271.002 CARTA - INTIMAÇÃO - Cumprimento de Sentença - Impugnação - Pagar quantia certa - Precatório - EXECUTADO

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69897645/02.271.002+CARTA+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+Impugna%C3%A7%C3%A3o+-+Pagar+quantia+certa+-+Precat%C3%B3rio+-+EXECUTADO.docx/0233bf44-c634-3e76-834f-b6806f8d43e3

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $intimacao.getDescrevePrazo()#end
Destinatário(a): $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos
Por meio desta carta, fica:
1. INTIMADO(A) para, querendo, impugnar a execução, no prazo de 30 (trinta) dias úteis e nos próprios autos (art. 535, CPC), a contar da data do recebimento desta intimação (Enunciado 13, Fonaje Cível).
2. ADVERTIDO(A) de que:
2.1. Não impugnada a execução ou rejeitadas as arguições da parte executada, expedir-se-á Precatório em favor da parte exequente (Decreto Judiciário nº 520/2020 do TJPR);
2.2. Caso alegue excesso de execução (parte exequente pleiteia quantia superior à resultante do título), caberá à parte executada declarar de imediato o valor que entende ser correto, sob pena de não conhecimento da arguição (art. 535, § 2º, CPC).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 02.272.001 CARTA - INTIMAÇÃO - Cumprimento da Sentença - Apresentar cálculo - OPV - EXECUTADO

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69897645/02.272.001+CARTA+-+INTIMA%C3%87%C3%83O+-+Cumprimento+da+Senten%C3%A7a+-+Apresentar+c%C3%A1lculo+-+OPV+-+EXECUTADO.docx/cbf0d8ea-3e45-fde0-1e5c-30c43a9b7aa9

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $intimacao.getDescrevePrazo()#end
Destinatário(a): $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos
Por meio desta carta, fica:
1. INTIMADO(A) a apresentar o cálculo de liquidação da requisição da Obrigação de Pequeno Valor (OPV), no prazo de 30 (trinta) dia úteis (art. 3º-A, Decreto Judiciário nº 382/2020 do TJPR), a contar da data do recebimento desta intimação (Enunciado 13, Fonaje Cível).
1.1. O cálculo de liquidação deve compreender o demonstrativo discriminado e atualizado do crédito, respeitados os índices estabelecidos em sentença, bem como especificados eventuais descontos obrigatórios (retenções de contribuição previdenciária e de imposto de renda) (art. 534, CPC).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 02.272.002 CARTA - INTIMAÇÃO - Cumprimento da Sentença - Apresentar cálculo - Precatório - EXECUTADO

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69897645/02.272.002+CARTA+-+INTIMA%C3%87%C3%83O+-+Cumprimento+da+Senten%C3%A7a+-+Apresentar+c%C3%A1lculo+-+Precat%C3%B3rio+-+EXECUTADO.docx/be228662-88c0-ef0c-ce0b-436f06492a62

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $intimacao.getDescrevePrazo()#end
Destinatário(a): $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos
Por meio desta carta, fica:
INTIMADO(A) a apresentar o demonstrativo discriminado de cálculo de liquidação do Ofício Precatório, na hipótese de “execução invertida”, no prazo de XX (xxxxx) dias úteis (art. 11, inc. VI-A, Decreto Judiciário nº 520/2020 do TJPR), a contar da data do recebimento desta intimação (Enunciado 13, Fonaje Cível).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 02.273.001 CARTA - INTIMAÇÃO - Audiência de Instrução e Julgamento - RECLAMADO

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69897645/02.273+CARTA+-+INTIMA%C3%87%C3%83O+-+Audi%C3%AAncia+de+Instru%C3%A7%C3%A3o+e+Julgamento+-+RECLAMADO.docx/55d3683d-f1c4-ed57-fff7-5f002ab14171

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $citacao.getDescrevePrazo()#end
Destinatário(a): $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos
Por meio desta carta, fica:
1. INTIMADO(A) a participar da $audienciaTipo designada
Data e Hora: $audienciaDataHora
Modalidade: $audienciaModalidade
IMPORTANTE:
a) Em caso de audiência na modalidade virtual (telepresencial), caberá ao(à) interessado(a) providenciar a estrutura técnica necessária (celular ou computador com internet), conforme instruções ao final deste documento;
b) Sendo inviável tecnicamente a participação em audiência telepresencial, deve comparecer presencialmente ao endereço informado no início deste documento, na data e hora marcadas, com antecedência mínima de 30 (trinta) minutos, levando um documento de identificação com foto;
c) Se não puder participar da audiência marcada, entre em contato antecipadamente com a Secretaria do Juizado e solicite a remarcação.
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
INSTRUÇÕES PARA PARTICIPAÇÃO DE AUDIÊNCIA NA MODALIDADE VIRTUAL:
[cel] Acesso à sala de Audiência Virtual:
[cel] A audiência virtual será realizada em sala virtual por meio da internet pela plataforma Microsoft Teams. / a) pelo endereço eletrônico https://projudi.tjpr.jus.br/projudi/, opção "Consulta por Chave de Validação", inserindo a "Chave da audiência/identificadora" $audienciaChave / b) por meio de link $audienciaLink / c) por meio de QR Code informado, apontando a câmera do celular para a figura abaixo: / $audienciaQRCode
[cel] Formas de acesso:
[cel] a) celular smartphone: instalar o aplicativo Microsoft Teams (não há necessidade de criação de conta); / b) computador em navegador da internet. / Para mais informações, acesse os vídeos instrutivos nos links https://youtu.be/WnqoRcZ_jHg e https://youtu.be/H9FhN10uuRw
[cel] Orientações para a realização de Audiência Virtual:
[cel] 1) Encontre um local silencioso para participar da audiência; / 2) Esteja com um documento oficial de identificação com foto em mãos (RG, CNH, Passaporte, Carteira de Trabalho), o qual deverá ser apresentado durante a audiência; / 3) Verifique se o celular smartphone ou computador utilizado possui conexão estável à internet e condições adequadas de tráfego de dados para garantia da qualidade de som e imagem; / 4) Verifique se o dispositivo é equipado com câmera e microfone em devido funcionamento; / 5) Entre no link de acesso com antecedência mínima de 15 (quinze) minutos; / 6) Caso necessite que seja apresentado algum documento do processo durante a audiência, solicite ao(à) condutor(a) da audiência seu compartilhamento na tela; / 7) Em caso de depoimento ou interrogatório, a pessoa questionada deverá estar sozinha no ambiente, exceto quando se tratar de menor de idade, o qual deverá estar acompanhado do representante legal.
```

---

## 02.273.002 CARTA - INTIMAÇÃO - Audiência de Instrução e Julgamento - RECLAMADO (Direito Privado)

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69897645/02.273.002+CARTA+-+INTIMA%C3%87%C3%83O+-+Audi%C3%AAncia+de+Instru%C3%A7%C3%A3o+e+Julgamento+-+RECLAMADO+%28Direito+Privado%29.docx/18677235-bdbe-8529-5923-bb43dd1438a7

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $citacao.getDescrevePrazo()#end
Destinatário(a): $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos
Por meio desta carta, fica:
1. INTIMADO(A) a participar da $audienciaTipo designada
Data e Hora: $audienciaDataHora
Modalidade: $audienciaModalidade
IMPORTANTE:
a) Em caso de audiência na modalidade virtual (telepresencial), caberá ao(à) interessado(a) providenciar a estrutura técnica necessária (celular ou computador com internet), conforme instruções ao final deste documento;
b) Sendo inviável tecnicamente a participação em audiência telepresencial, deve comparecer presencialmente ao endereço informado no início deste documento, na data e hora marcadas, com antecedência mínima de 30 (trinta) minutos, levando um documento de identificação com foto;
c) Se não puder participar da audiência marcada, entre em contato antecipadamente com a Secretaria do Juizado e solicite a remarcação.
2. ADVERTIDO(A) de que:
2.1. Em caso de não comparecimento na audiência sem justificativa, ocorrerá o julgamento do processo considerando verdadeiras as informações do(a) reclamante (art. 20, Lei nº 9.099/1995);
2.2. Caso deseje, poderá levar, no máximo, até 3 (três) testemunhas à audiência.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
INSTRUÇÕES PARA PARTICIPAÇÃO DE AUDIÊNCIA NA MODALIDADE VIRTUAL:
[cel] Acesso à sala de Audiência Virtual:
[cel] A audiência virtual será realizada em sala virtual por meio da internet pela plataforma Microsoft Teams. / a) pelo endereço eletrônico https://projudi.tjpr.jus.br/projudi/, opção "Consulta por Chave de Validação", inserindo a "Chave da audiência/identificadora" $audienciaChave / b) por meio de link $audienciaLink / c) por meio de QR Code informado, apontando a câmera do celular para a figura abaixo: / $audienciaQRCode
[cel] Formas de acesso:
[cel] a) celular smartphone: instalar o aplicativo Microsoft Teams (não há necessidade de criação de conta); / b) computador em navegador da internet. / Para mais informações, acesse os vídeos instrutivos nos links https://youtu.be/WnqoRcZ_jHg e https://youtu.be/H9FhN10uuRw
[cel] Orientações para a realização de Audiência Virtual:
[cel] 1) Encontre um local silencioso para participar da audiência; / 2) Esteja com um documento oficial de identificação com foto em mãos (RG, CNH, Passaporte, Carteira de Trabalho), o qual deverá ser apresentado durante a audiência; / 3) Verifique se o celular smartphone ou computador utilizado possui conexão estável à internet e condições adequadas de tráfego de dados para garantia da qualidade de som e imagem; / 4) Verifique se o dispositivo é equipado com câmera e microfone em devido funcionamento; / 5) Entre no link de acesso com antecedência mínima de 15 (quinze) minutos; / 6) Caso necessite que seja apresentado algum documento do processo durante a audiência, solicite ao(à) condutor(a) da audiência seu compartilhamento na tela; / 7) Em caso de depoimento ou interrogatório, a pessoa questionada deverá estar sozinha no ambiente, exceto quando se tratar de menor de idade, o qual deverá estar acompanhado do representante legal.
```

---

## 02.274 CARTA - INTIMAÇÃO - Manifestação sobre cálculo e retenção legal - OPV - EXEQUENTE

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69897645/02.274+CARTA+-+INTIMA%C3%87%C3%83O+-+Manifesta%C3%A7%C3%A3o+sobre+c%C3%A1lculo+e+reten%C3%A7%C3%A3o+legal+-+OPV+-+EXEQUENTE.docx/d44e2d38-7e6e-5d97-22cc-c758b7c2c0a7

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $intimacao.getDescrevePrazo()#end
Destinatário(a): $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos
Por meio desta carta, fica:
1. INTIMADO(A) a manifestar-se sobre o cálculo de liquidação e da retenção legal (em anexo), no prazo de 10 (dez) dias úteis (art. 3º, § 3º, Decreto Judiciário nº 382/2020 do TJPR), a contar da data do recebimento desta intimação (Enunciado 13, Fonaje Cível).
2. ADVERTIDO(A) de que a renúncia ou o decurso do prazo sem manifestação implica concordância com os valores apresentados pela parte executada.
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```
