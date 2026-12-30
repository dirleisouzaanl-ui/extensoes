# 04. Carta Precatória — modelos GESPRIJUD (Juizado Especial Cível)

- Tipo de cumprimento (PROJUDI): Carta Precatória (PARA OUTROS ESTADOS)
- Tipo de documento: Carta Precatória
- Fonte: https://gesprijud.tjpr.jus.br/quadros-de-modelos-projudi-juizados (coleta em 30/12/2026)
- Texto extraído dos arquivos .docx de consulta. `[cel]` marca conteúdo de célula de tabela; ` / ` separa parágrafos dentro da célula.
- A expedição real deve usar o modelo de mesmo nome no PROJUDI, que pode estar mais atualizado.

---

## TEMPLATE TEMPLATE - CARTA PRECATÓRIA - JECÍVEL

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/TEMPLATE+-+CARTA+PRECAT%C3%93RIA.docx/a6a4df23-7f91-0ee7-3653-e6d314488105

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o **NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
X. XXX
X. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 04.200 CARTA PRECATÓRIA - Constatação

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.200+CARTA+PRECAT%C3%93RIA+-+Constata%C3%A7%C3%A3o.docx/57c239ed-adf8-d96f-603e-42f0eb530888

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != ““ )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o **NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à CONSTATAÇÃO, mediante lavratura de Auto, de eventual: XXX.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
```

---

## 04.201 CARTA PRECATÓRIA - Remoção

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.201+CARTA+PRECAT%C3%93RIA+-+Remo%C3%A7%C3%A3o.docx/9dbb3b98-a1fa-afc6-a0bc-5f0828264c84

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o **NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à REMOÇÃO do(s) seguinte(s) bem(ns): [INSERIR DESCRIÇÃO DO(S) BEM(NS)], no endereço (inserir endereço de cumprimento da remoção), depositando-o(s) junto à parte exequente.
Poderá o(a) Oficial de Justiça requerer autorização judicial para ordem de arrombamento e reforço policial, caso necessários para o efetivo cumprimento da remoção, observando-se as prerrogativas contidas no art. 212, § 2º, do Código de Processo Civil.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
```

---

## 04.202 CARTA PRECATÓRIA - CITAÇÃO - IDPJ

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.202+CARTA+PRECAT%C3%93RIA+-+CITA%C3%87%C3%83O+-+IDPJ.docx/949dcd75-1e9a-3974-f287-03fcc865b6fe

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. CITAÇÃO sobre o PEDIDO DE DESCONSIDERAÇÃO DA PERSONALIDADE JURÍDICA da(s) pessoa(s) jurídica(s) requerida(s).
2. INTIMAÇÃO para que se manifeste(m), no prazo de 15 (quinze) dias úteis, a contar da data de recebimento desta intimação (Enunciado 13, Fonaje), apresentando suas razões e provas cabíveis.
3. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 04.203 CARTA PRECATÓRIA - CITAÇÃO - Execução de título extrajudicial

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.203+CARTA+PRECAT%C3%93RIA+-+CITA%C3%87%C3%83O+-+Execu%C3%A7%C3%A3o+de+t%C3%ADtulo+extrajudicial.docx/692cdcdf-05e3-7e8b-b90c-0de2ccf86a7a

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. CITAÇÃO sobre o PEDIDO INICIAL do processo.
2. INTIMAÇÃO:
2.1. A pagar o valor de $processoCivelValorAcao, conforme cálculos em anexo, acrescido de correção monetária e juros moratórios até a data do efetivo pagamento;
2.2. Cumprir o determinado no item 2.1 no prazo de 3 (três) dias úteis, a contar da data do recebimento desta intimação (Enunciado 13, Fonaje).
3. ADVERTÊNCIA de que:
3.1. A dívida poderá ser parcelada em até 6 (seis) vezes, mediante depósito de 30% (trinta por cento) de entrada (art. 916, CPC);
3.2. O não pagamento voluntário ocasionará a penhora de bens;
3.3. Realizada a penhora de bens, o(a) devedor será chamado(a) para comparecer a uma audiência de conciliação, quando poderá oferecer resposta à execução por meio de embargos (art. 53, § 1º, Lei nº 9.099/1995);
3.4. Independentemente de penhora, poderá solicitar a realização de uma audiência de conciliação em qualquer fase do processo.
4. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 04.204 CARTA PRECATÓRIA - CITAÇÃO e INTIMAÇÃO - Audiência Conciliação - RECLAMADO P. FÍSICA

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.204+CARTA+PRECAT%C3%93RIA+-+CITA%C3%87%C3%83O+e+INTIMA%C3%87%C3%83O+-+Audi%C3%AAncia+-+RECLAMADO+P.+F%C3%8DSICA.docx/b9d922ed-648c-1018-114d-199b2f146c30

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. CITAÇÃO sobre o PEDIDO INICIAL do processo.
2. INTIMAÇÃO a participar da $audienciaTipo designada
Data e Hora: $audienciaDataHora
Modalidade: $audienciaModalidade
3. ADVERTÊNCIA de que:
3.1. Não participar da audiência e não justificar o motivo poderá ocasionar o julgamento do processo considerando verdadeiras as informações do(a) reclamante (art. 18, § 1º, Lei nº 9.099/1995);
3.2. Caso não tenha acordo na audiência de conciliação, a ação poderá ser julgada antecipadamente ou, se for o caso, ser marcada uma audiência de instrução e julgamento, onde serão ouvidas testemunhas e apresentadas outras provas (art. 28, Lei nº 9.099/1995);
3.3. Não é necessária a assistência por advogado(a) na audiência de conciliação (Enunciado 36, Fonaje).
EM CASO DE AUDIÊNCIA NA MODALIDADE VIRTUAL, DEVE PROCEDER À:
4. INDAGAÇÃO à parte se possui estrutura técnica (celular ou computador com internet) para a participação, conforme instruções ao final deste documento.
PODERÁ PARTICIPAR DA AUDIÊNCIA VIRTUAL DE FORMA TELEPRESENCIAL: (    ) SIM (    ) NÃO
IMPORTANTE:
a) Sendo inviável tecnicamente a participação em audiência telepresencial, deve informar imediatamente a situação ao(à) Oficial(a) de Justiça cumpridor(a) da diligência ou à Secretaria da Unidade Judiciária deprecada, que orientará a respeito da possibilidade de disponibilização de sala equipada para realização da audiência por videoconferência em sua sede, na data e hora marcadas, devendo comparecer com antecedência mínima de 30 (trinta) minutos e levar um documento de identificação com foto;
b) Se não puder participar da audiência marcada, deve entrar em contato antecipadamente com as Secretarias das Unidades Judiciárias Juizados deprecante ou deprecada e solicitar a remarcação.
5. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como, deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
INSTRUÇÕES PARA PARTICIPAÇÃO DE AUDIÊNCIA NA MODALIDADE VIRTUAL:
[cel] Acesso à sala de Audiência Virtual:
[cel] A audiência virtual será realizada em sala virtual por meio da internet pela plataforma Microsoft Teams. / a) pelo endereço eletrônico https://projudi.tjpr.jus.br/projudi/, opção "Consulta por Chave de Validação", inserindo a "Chave da audiência/identificadora" $audienciaChave / b) por meio de link $audienciaLink / c) por meio de QR Code informado, apontando a câmera do celular para a figura abaixo: / $audienciaQRCode
[cel] Formas de acesso:
[cel] a) celular smartphone: instalar o aplicativo Microsoft Teams (não há necessidade de criação de conta); / b) computador em navegador da internet. / Para mais informações, acesse os vídeos instrutivos nos links https://youtu.be/WnqoRcZ_jHg e https://youtu.be/H9FhN10uuRw
[cel] Orientações para a realização de Audiência Virtual: / Para mais informações, acesse o vídeo apontando a câmera do celular para a figura abaixo: / $qrCodeAudienciaConciliacaoJEC
[cel] 1) Encontre um local silencioso para participar da audiência; / 2) Esteja com um documento oficial de identificação com foto em mãos (RG, CNH, Passaporte, Carteira de Trabalho), o qual deverá ser apresentado durante a audiência; / 3) Verifique se o celular smartphone ou computador utilizado possui conexão estável à internet e condições adequadas de tráfego de dados para garantia da qualidade de som e imagem; / 4) Verifique se o dispositivo é equipado com câmera e microfone em devido funcionamento; / 5) Entre no link de acesso com antecedência mínima de 15 (quinze) minutos; / 6) Caso necessite que seja apresentado algum documento do processo durante a audiência, solicite ao(à) condutor(a) da audiência seu compartilhamento na tela; / 7) Em caso de depoimento ou interrogatório, a pessoa questionada deverá estar sozinha no ambiente, exceto quando se tratar de menor de idade, o qual deverá estar acompanhado do representante legal.
```

---

## 04.205 CARTA PRECATÓRIA - CITAÇÃO e INTIMAÇÃO - Audiência Conciliação - RECLAMADO P. JURÍDICA

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.205+CARTA+PRECAT%C3%93RIA+-+CITA%C3%87%C3%83O+e+INTIMA%C3%87%C3%83O+-+Audi%C3%AAncia+-+RECLAMADO+P.+JUR%C3%8DDICA.docx/5dc0837e-2b13-230a-d1bb-857c6d933990

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. CITAÇÃO sobre o PEDIDO INICIAL do processo;
2. INTIMAÇÃO a participar da $audienciaTipo designada
Data e Hora: $audienciaDataHora
Modalidade: $audienciaModalidade
3. ADVERTÊNCIA de que:
3.1. Não participar da audiência e não justificar o motivo poderá ocasionar o julgamento do processo considerando verdadeiras as informações do(a) reclamante (art. 18, § 1º, Lei nº 9.099/1995);
3.2. Pessoa jurídica ou titular de firma individual poderá ser representado(a) por preposto credenciado, munido de carta de preposição com poderes para transigir (fazer acordo), sem haver necessidade de vínculo empregatício (art. 9º, § 4º, Lei nº 9.099/1995);
3.3. Caso não tenha acordo na audiência de conciliação, a ação poderá ser julgada antecipadamente ou, se for o caso, ser marcada uma audiência de instrução e julgamento, onde serão ouvidas testemunhas e apresentadas outras provas (art. 28, Lei nº 9.099/1995);
3.4. Tratando-se de relação de consumo, adverte-se que poderá ser determinada a inversão do ônus da prova, conforme o art. 6º, inc. VIII, do Código de Defesa do Consumidor;
3.5. Não é necessária a assistência por advogado(a) na audiência de conciliação. (Enunciado 36, Fonaje).
EM CASO DE AUDIÊNCIA NA MODALIDADE VIRTUAL, DEVE PROCEDER À:
4. INDAGAÇÃO à parte se possui estrutura técnica (celular ou computador com internet) para a participação, conforme instruções ao final deste documento.
PODERÁ PARTICIPAR DA AUDIÊNCIA VIRTUAL DE FORMA TELEPRESENCIAL: (    ) SIM (    ) NÃO
IMPORTANTE:
a) Sendo inviável tecnicamente a participação em audiência telepresencial, deve informar imediatamente a situação ao(à) Oficial(a) de Justiça cumpridor(a) da diligência ou à Secretaria da Unidade Judiciária deprecada, que orientará a respeito da possibilidade de disponibilização de sala equipada para realização da audiência por videoconferência em sua sede, na data e hora marcadas, devendo comparecer com antecedência mínima de 30 (trinta) minutos e levar um documento de identificação com foto;
b) Se não puder participar da audiência marcada, deve entrar em contato antecipadamente com as Secretarias das Unidades Judiciárias Juizados deprecante ou deprecada e solicitar a remarcação.
5. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
INSTRUÇÕES PARA PARTICIPAÇÃO DE AUDIÊNCIA NA MODALIDADE VIRTUAL:
[cel] Acesso à sala de Audiência Virtual:
[cel] A audiência virtual será realizada em sala virtual por meio da internet pela plataforma Microsoft Teams. / a) pelo endereço eletrônico https://projudi.tjpr.jus.br/projudi/, opção "Consulta por Chave de Validação", inserindo a "Chave da audiência/identificadora" $audienciaChave / b) por meio de link $audienciaLink / c) por meio de QR Code informado, apontando a câmera do celular para a figura abaixo: / $audienciaQRCode
[cel] Formas de acesso:
[cel] a) celular smartphone: instalar o aplicativo Microsoft Teams (não há necessidade de criação de conta); / b) computador em navegador da internet. / Para mais informações, acesse os vídeos instrutivos nos links https://youtu.be/WnqoRcZ_jHg e https://youtu.be/H9FhN10uuRw
[cel] Orientações para a realização de Audiência Virtual: / Para mais informações, acesse o vídeo apontando a câmera do celular para a figura abaixo: / $qrCodeAudienciaConciliacaoJEC
[cel] 1) Encontre um local silencioso para participar da audiência; / 2) Esteja com um documento oficial de identificação com foto em mãos (RG, CNH, Passaporte, Carteira de Trabalho), o qual deverá ser apresentado durante a audiência; / 3) Verifique se o celular smartphone ou computador utilizado possui conexão estável à internet e condições adequadas de tráfego de dados para garantia da qualidade de som e imagem; / 4) Verifique se o dispositivo é equipado com câmera e microfone em devido funcionamento; / 5) Entre no link de acesso com antecedência mínima de 15 (quinze) minutos; / 6) Caso necessite que seja apresentado algum documento do processo durante a audiência, solicite ao(à) condutor(a) da audiência seu compartilhamento na tela; / 7) Em caso de depoimento ou interrogatório, a pessoa questionada deverá estar sozinha no ambiente, exceto quando se tratar de menor de idade, o qual deverá estar acompanhado do representante legal.
```

---

## 04.207 CARTA PRECATÓRIA - INTIMAÇÃO - Audiência Conciliação ou AIJ - RECLAMANTE

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.207+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Audi%C3%AAncia+-+RECLAMANTE.docx/e889bc94-f540-cccb-4d7f-6fb247d55b71

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. INTIMAÇÃO a participar da $audienciaTipo designada
Data e Hora: $audienciaDataHora
Modalidade: $audienciaModalidade
2. ADVERTÊNCIA de que o não comparecimento à audiência sem justificativa anterior ocasionará o arquivamento do processo e a cobrança de custas (Lei nº 18.413/2014).
EM CASO DE AUDIÊNCIA NA MODALIDADE VIRTUAL, DEVE PROCEDER À:
3. INDAGAÇÃO à parte se possui estrutura técnica (celular ou computador com internet) para a participação, conforme instruções ao final deste documento.
PODERÁ PARTICIPAR DA AUDIÊNCIA VIRTUAL DE FORMA TELEPRESENCIAL: (    ) SIM (    ) NÃO
IMPORTANTE:
a) Sendo inviável tecnicamente a participação em audiência telepresencial, deve informar imediatamente a situação ao(à) Oficial(a) de Justiça cumpridor(a) da diligência ou à Secretaria da Unidade Judiciária deprecada, que orientará a respeito da possibilidade de disponibilização de sala equipada para realização da audiência por videoconferência em sua sede, na data e hora marcadas, devendo comparecer com antecedência mínima de 30 (trinta) minutos e levar um documento de identificação com foto;
b) Se não puder participar da audiência marcada, deve entrar em contato antecipadamente com as Secretarias das Unidades Judiciárias Juizados deprecante ou deprecada e solicitar a remarcação.
4. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
INSTRUÇÕES PARA PARTICIPAÇÃO DE AUDIÊNCIA NA MODALIDADE VIRTUAL:
[cel] Acesso à sala de Audiência Virtual:
[cel] A audiência virtual será realizada em sala virtual por meio da internet pela plataforma Microsoft Teams. / a) pelo endereço eletrônico https://projudi.tjpr.jus.br/projudi/, opção "Consulta por Chave de Validação", inserindo a "Chave da audiência/identificadora" $audienciaChave / b) por meio de link $audienciaLink / c) por meio de QR Code informado, apontando a câmera do celular para a figura abaixo: / $audienciaQRCode
[cel] Formas de acesso:
[cel] a) celular smartphone: instalar o aplicativo Microsoft Teams (não há necessidade de criação de conta); / b) computador em navegador da internet. / Para mais informações, acesse os vídeos instrutivos nos links https://youtu.be/WnqoRcZ_jHg e https://youtu.be/H9FhN10uuRw
[cel] Orientações para a realização de Audiência Virtual: / Para mais informações, acesse o vídeo apontando a câmera do celular para a figura abaixo: / $qrCodeAudienciaConciliacaoJEC
[cel] 1) Encontre um local silencioso para participar da audiência; / 2) Esteja com um documento oficial de identificação com foto em mãos (RG, CNH, Passaporte, Carteira de Trabalho), o qual deverá ser apresentado durante a audiência; / 3) Verifique se o celular smartphone ou computador utilizado possui conexão estável à internet e condições adequadas de tráfego de dados para garantia da qualidade de som e imagem; / 4) Verifique se o dispositivo é equipado com câmera e microfone em devido funcionamento; / 5) Entre no link de acesso com antecedência mínima de 15 (quinze) minutos; / 6) Caso necessite que seja apresentado algum documento do processo durante a audiência, solicite ao(à) condutor(a) da audiência seu compartilhamento na tela; / 7) Em caso de depoimento ou interrogatório, a pessoa questionada deverá estar sozinha no ambiente, exceto quando se tratar de menor de idade, o qual deverá estar acompanhado do representante legal.
```

---

## 04.208.001 CARTA PRECATÓRIA - INTIMAÇÃO - Audiência de Instrução e Julgamento - RECLAMADO

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.208+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Audi%C3%AAncia+-+TESTEMUNHA.docx/1203ece3-e3de-98b7-3b86-c382c917a041

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. INTIMAÇÃO a participar da $audienciaTipo designada
Data e Hora: $audienciaDataHora
Modalidade: $audienciaModalidade
2. ADVERTÊNCIA de que, em caso de não comparecimento na audiência sem justificativa, ocorrerá o julgamento do processo considerando verdadeiras as informações do(a) reclamante (art. 20, Lei nº 9.099/1995).
EM CASO DE AUDIÊNCIA NA MODALIDADE VIRTUAL, DEVE PROCEDER À:
3. INDAGAÇÃO à parte se possui estrutura técnica (celular ou computador com internet) para a participação, conforme instruções ao final deste documento.
PODERÁ PARTICIPAR DA AUDIÊNCIA VIRTUAL DE FORMA TELEPRESENCIAL: (    ) SIM (    ) NÃO
IMPORTANTE:
a) Sendo inviável tecnicamente a participação em audiência telepresencial, deve informar imediatamente a situação ao(à) Oficial(a) de Justiça cumpridor(a) da diligência ou à Secretaria da Unidade Judiciária deprecada, que orientará a respeito da possibilidade de disponibilização de sala equipada para realização da audiência por videoconferência em sua sede, na data e hora marcadas, devendo comparecer com antecedência mínima de 30 (trinta) minutos e levar um documento de identificação com foto;
b) Se não puder participar da audiência marcada, deve entrar em contato antecipadamente com as Secretarias das Unidades Judiciárias Juizados deprecante ou deprecada e solicitar a remarcação.
4. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
INSTRUÇÕES PARA PARTICIPAÇÃO DE AUDIÊNCIA NA MODALIDADE VIRTUAL:
[cel] Acesso à sala de Audiência Virtual:
[cel] A audiência virtual será realizada em sala virtual por meio da internet pela plataforma Microsoft Teams. / a) pelo endereço eletrônico https://projudi.tjpr.jus.br/projudi/, opção "Consulta por Chave de Validação", inserindo a "Chave da audiência/identificadora" $audienciaChave / b) por meio de link $audienciaLink / c) por meio de QR Code informado, apontando a câmera do celular para a figura abaixo: / $audienciaQRCode
[cel] Formas de acesso:
[cel] a) celular smartphone: instalar o aplicativo Microsoft Teams (não há necessidade de criação de conta); / b) computador em navegador da internet. / Para mais informações, acesse os vídeos instrutivos nos links https://youtu.be/WnqoRcZ_jHg e https://youtu.be/H9FhN10uuRw
[cel] Orientações para a realização de Audiência Virtual: / Para mais informações, acesse o vídeo apontando a câmera do celular para a figura abaixo: / $qrCodeAudienciaConciliacaoJEC
[cel] 1) Encontre um local silencioso para participar da audiência; / 2) Esteja com um documento oficial de identificação com foto em mãos (RG, CNH, Passaporte, Carteira de Trabalho), o qual deverá ser apresentado durante a audiência; / 3) Verifique se o celular smartphone ou computador utilizado possui conexão estável à internet e condições adequadas de tráfego de dados para garantia da qualidade de som e imagem; / 4) Verifique se o dispositivo é equipado com câmera e microfone em devido funcionamento; / 5) Entre no link de acesso com antecedência mínima de 15 (quinze) minutos; / 6) Caso necessite que seja apresentado algum documento do processo durante a audiência, solicite ao(à) condutor(a) da audiência seu compartilhamento na tela; / 7) Em caso de depoimento ou interrogatório, a pessoa questionada deverá estar sozinha no ambiente, exceto quando se tratar de menor de idade, o qual deverá estar acompanhado do representante legal.
```

---

## 04.208.002 CARTA PRECATÓRIA - INTIMAÇÃO - Audiência de Instrução e Julgamento - TESTEMUNHA

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.208.002+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Audi%C3%AAncia+de+Instru%C3%A7%C3%A3o+e+Julgamento+-+TESTEMUNHA.docx/d18de6ba-09c9-999c-9304-03fba7056da3

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. INTIMAÇÃO a participar da $audienciaTipo designada
Data e Hora: $audienciaDataHora
Modalidade: $audienciaModalidade
2. ADVERTÊNCIA de que:
2.1. Se verificada a ausência sem justificativa anterior, poderá pagar as despesas do adiamento da audiência (art. 455, § 5º, CPC);
2.2. Se verificada a ausência sem justificativa, será expedido mandado de condução coercitiva, para que o(a) Oficial de Justiça lhe traga à audiência independentemente de sua vontade;
2.3. O(A) Juiz(a) poderá aplicar multa à testemunha faltosa, sem prejuízo de processo penal por crime de desobediência, e condená-la ao pagamento das custas da diligência do(a) Oficial(a) de Justiça.
EM CASO DE AUDIÊNCIA NA MODALIDADE VIRTUAL, DEVE PROCEDER À:
3. INDAGAÇÃO à parte se possui estrutura técnica (celular ou computador com internet) para a participação, conforme instruções ao final deste documento.
PODERÁ PARTICIPAR DA AUDIÊNCIA VIRTUAL DE FORMA TELEPRESENCIAL: (    ) SIM (    ) NÃO
IMPORTANTE:
a) Sendo inviável tecnicamente a participação em audiência telepresencial, deve informar imediatamente a situação ao(à) Oficial(a) de Justiça cumpridor(a) da diligência ou à Secretaria da Unidade Judiciária deprecada, que orientará a respeito da possibilidade de disponibilização de sala equipada para realização da audiência por videoconferência em sua sede, na data e hora marcadas, devendo comparecer com antecedência mínima de 30 (trinta) minutos e levar um documento de identificação com foto;
b) Se não puder participar da audiência marcada, deve entrar em contato antecipadamente com as Secretarias das Unidades Judiciárias Juizados deprecante ou deprecada e solicitar a remarcação.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
INSTRUÇÕES PARA PARTICIPAÇÃO DE AUDIÊNCIA NA MODALIDADE VIRTUAL:
[cel] Acesso à sala de Audiência Virtual:
[cel] A audiência virtual será realizada em sala virtual por meio da internet pela plataforma Microsoft Teams. / a) pelo endereço eletrônico https://projudi.tjpr.jus.br/projudi/, opção "Consulta por Chave de Validação", inserindo a "Chave da audiência/identificadora" $audienciaChave / b) por meio de link $audienciaLink / c) por meio de QR Code informado, apontando a câmera do celular para a figura abaixo: / $audienciaQRCode
[cel] Formas de acesso:
[cel] a) celular smartphone: instalar o aplicativo Microsoft Teams (não há necessidade de criação de conta); / b) computador em navegador da internet. / Para mais informações, acesse os vídeos instrutivos nos links https://youtu.be/WnqoRcZ_jHg e https://youtu.be/H9FhN10uuRw
[cel] Orientações para a realização de Audiência Virtual:
[cel] 1) Encontre um local silencioso para participar da audiência; / 2) Esteja com um documento oficial de identificação com foto em mãos (RG, CNH, Passaporte, Carteira de Trabalho), o qual deverá ser apresentado durante a audiência; / 3) Verifique se o celular smartphone ou computador utilizado possui conexão estável à internet e condições adequadas de tráfego de dados para garantia da qualidade de som e imagem; / 4) Verifique se o dispositivo é equipado com câmera e microfone em devido funcionamento; / 5) Entre no link de acesso com antecedência mínima de 15 (quinze) minutos; / 6) Caso necessite que seja apresentado algum documento do processo durante a audiência, solicite ao(à) condutor(a) da audiência seu compartilhamento na tela; / 7) Em caso de depoimento ou interrogatório, a pessoa questionada deverá estar sozinha no ambiente, exceto quando se tratar de menor de idade, o qual deverá estar acompanhado do representante legal.
```

---

## 04.209 CARTA PRECATÓRIA - INTIMAÇÃO - Custas não comparecimento em audiência - RECLAMANTE

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.209+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Custas+n%C3%A3o+comparecimento+em+audi%C3%AAncia+-+RECLAMANTE.docx/a608b88e-e58c-fbc2-b154-79e2114dd3ec

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. INTIMAÇÃO para:
1.1. Efetuar o pagamento das custas pelo não comparecimento à audiência;
1.2. Cumprir o determinado no item 1.1 no prazo correspondente à data do vencimento da guia de recolhimento de custas em anexo.
2. ADVERTÊNCIA de que, caso não haja o pagamento da guia de custas dentro do prazo, o valor será levado a protesto em cartório, sem prejuízo da inclusão do nome nos órgãos de proteção ao crédito (SPC/SERASA).
3. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 04.210 CARTA PRECATÓRIA - INTIMAÇÃO - Decisão Liminar

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.210+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Decis%C3%A3o+Liminar.docx/c2c1ff9a-3e0a-a902-d1df-c9fc9ba77629

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. INTIMAÇÃO sobre:
1.1. A decisão (em anexo) dada pelo(a) Juiz(a) nos autos acima indicados, que determinou: (inserir o conteúdo da decisão);
1.2. O prazo de xx (xxxxxxxxx) dias/meses para cumprir a decisão, a contar da data do recebimento desta intimação (Enunciado 13, Fonaje).
2. ADVERTÊNCIA de que, se não houver o cumprimento da decisão no prazo, (descrever consequência).
3. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 04.211 CARTA PRECATÓRIA - INTIMAÇÃO - Sentença - RECLAMADO

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.211+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Senten%C3%A7a+-+RECLAMADO.docx/59e43bd5-1888-38bc-041a-4253c234098c

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. INTIMAÇÃO sobre:
1.1. O conteúdo da sentença (em anexo) dada pelo(a) Juiz(a) no processo acima indicado;
1.2. A possibilidade de recorrer, no prazo de 10 (dez) dias úteis, a contar da data de recebimento desta intimação (Enunciado 13, Fonaje), por meio de advogado(a) e efetuando o pagamento das custas recursais, exceto nos casos de Gratuidade da Justiça (arts. 41 e 42, Lei nº 9.099/1995; Lei nº 18.413/2014).
2. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 04.212 CARTA PRECATÓRIA - INTIMAÇÃO - Sentença - RECLAMANTE

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.212+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Senten%C3%A7a+-+RECLAMANTE.docx/91a96bd9-35e6-242d-29bf-39f1a8844b97

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. INTIMAÇÃO sobre:
1.1. O conteúdo da sentença (em anexo) dada pelo(a) Juiz(a) no processo acima indicado;
1.2. A possibilidade de recorrer, no prazo de 10 (dez) dias úteis, a contar da data de recebimento desta intimação (Enunciado 13, Fonaje), por meio de advogado(a) e efetuando o pagamento das custas recursais, exceto nos casos de Gratuidade da Justiça (arts. 41 e 42, Lei nº 9.099/1995; Lei nº 18.413/2014).
2. ADVERTÊNCIA de que o decidido em sentença apenas terá seu cumprimento iniciado caso quem ganhou a causa (parte exequente) requeira sua execução.
3. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 04.213 CARTA PRECATÓRIA - INTIMAÇÃO - Cumprimento de Sentença - RECLAMANTE

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.213+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+RECLAMANTE.docx/4d18b041-275c-fb98-a910-6280089edb3d

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. INTIMAÇÃO para:
1.1. Entrar em contato com a Secretaria do Juizado para dizer se pretende dar continuidade ao processo com a execução da sentença;
1.2. Cumprir o determinado no item 1.1 no prazo de 15 (quinze) dias úteis, a contar da data do recebimento desta intimação (Enunciado 13, FONAJE).
2. ADVERTÊNCIA de que, caso não se manifeste no prazo, o processo será arquivado.
3. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 04.214 CARTA PRECATÓRIA - INTIMAÇÃO - Cumprimento de Sentença - RECLAMADO

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.214+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+RECLAMADO.docx/068e8719-41d9-a20e-a485-13fca51f5201

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. INTIMAÇÃO para:
1.1. Efetuar o pagamento do valor da condenação de $processoCivelValorAcao, conforme cálculos em anexo, acrescido de correção monetária e juros moratórios até a data do efetivo pagamento;
1.2. Cumprir o determinado no item 1.1 no prazo de 15 (quinze) dias úteis, a contar da data do recebimento desta intimação (Enunciado 13, Fonaje).
2. ADVERTÊNCIA de que:
2.1. Se não ocorrer o pagamento no prazo, haverá o acréscimo de 10% (dez por cento) de multa sobre o valor atualizado da condenação;
2.2. O não pagamento voluntário ocasionará a penhora de bens;
2.3. Poderá apresentar impugnação à execução, no prazo de 15 (quinze) dias úteis, independentemente de penhora ou nova intimação, contados a partir do final do prazo para pagamento (art. 52, Lei nº 9.099/1995 c/c art. 525, CPC).
3. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 04.215.001 CARTA PRECATÓRIA - INTIMAÇÃO - Execução de Título Extrajudicial - Audiência Pós Penhora - EXECUTADO

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.215.001+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Execu%C3%A7%C3%A3o+de+T%C3%ADtulo+Extrajudicial+-+Audi%C3%AAncia+P%C3%B3s+Penhora+-+EXECUTADO/488f8e5a-6bc4-9710-aa76-35d7e3dccc61

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. INTIMAÇÃO a participar da $audienciaTipo designada nos termos do art. 53 da Lei nº 9.099/1995
Data e Hora: $audienciaDataHora
Modalidade: $audienciaModalidade
2. ADVERTÊNCIA de que:
2.1. Nesta audiência, haverá a oportunidade de oferecer resposta à execução por meio de embargos, a respeito de alguma irregularidade na execução (art. 53, § 1º, Lei nº 9.099/1995);
2.2. O não comparecimento à audiência ocasionará a continuação da execução.
EM CASO DE AUDIÊNCIA NA MODALIDADE VIRTUAL, DEVE PROCEDER À:
3. INDAGAÇÃO à parte se possui estrutura técnica (celular ou computador com internet) para a participação, conforme instruções ao final deste documento.
PODERÁ PARTICIPAR DA AUDIÊNCIA VIRTUAL DE FORMA TELEPRESENCIAL: (    ) SIM (    ) NÃO
IMPORTANTE:
a) Sendo inviável tecnicamente a participação em audiência telepresencial, deve informar imediatamente a situação ao(à) Oficial(a) de Justiça cumpridor(a) da diligência ou à Secretaria da Unidade Judiciária deprecada, que orientará a respeito da possibilidade de disponibilização de sala equipada para realização da audiência por videoconferência em sua sede, na data e hora marcadas, devendo comparecer com antecedência mínima de 30 (trinta) minutos e levar um documento de identificação com foto;
b) Se não puder participar da audiência marcada, deve entrar em contato antecipadamente com as Secretarias das Unidades Judiciárias Juizados deprecante ou deprecada e solicitar a remarcação.
4. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
INSTRUÇÕES PARA PARTICIPAÇÃO DE AUDIÊNCIA NA MODALIDADE VIRTUAL:
[cel] Acesso à sala de Audiência Virtual:
[cel] A audiência virtual será realizada em sala virtual por meio da internet pela plataforma Microsoft Teams. / a) pelo endereço eletrônico https://projudi.tjpr.jus.br/projudi/, opção "Consulta por Chave de Validação", inserindo a "Chave da audiência/identificadora" $audienciaChave / b) por meio de link $audienciaLink / c) por meio de QR Code informado, apontando a câmera do celular para a figura abaixo: / $audienciaQRCode
[cel] Formas de acesso:
[cel] a) celular smartphone: instalar o aplicativo Microsoft Teams (não há necessidade de criação de conta); / b) computador em navegador da internet. / Para mais informações, acesse os vídeos instrutivos nos links https://youtu.be/WnqoRcZ_jHg e https://youtu.be/H9FhN10uuRw
[cel] Orientações para a realização de Audiência Virtual: / Para mais informações, acesse o vídeo apontando a câmera do celular para a figura abaixo: / $qrCodeAudienciaConciliacaoJEC
[cel] 1) Encontre um local silencioso para participar da audiência; / 2) Esteja com um documento oficial de identificação com foto em mãos (RG, CNH, Passaporte, Carteira de Trabalho), o qual deverá ser apresentado durante a audiência; / 3) Verifique se o celular smartphone ou computador utilizado possui conexão estável à internet e condições adequadas de tráfego de dados para garantia da qualidade de som e imagem; / 4) Verifique se o dispositivo é equipado com câmera e microfone em devido funcionamento; / 5) Entre no link de acesso com antecedência mínima de 15 (quinze) minutos; / 6) Caso necessite que seja apresentado algum documento do processo durante a audiência, solicite ao(à) condutor(a) da audiência seu compartilhamento na tela; / 7) Em caso de depoimento ou interrogatório, a pessoa questionada deverá estar sozinha no ambiente, exceto quando se tratar de menor de idade, o qual deverá estar acompanhado do representante legal.
```

---

## 04.215.002 CARTA PRECATÓRIA - INTIMAÇÃO - Execução de Título Extrajudicial - SISBAJUD - Audiência Pós Penhora - EXECUTADO

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.215.002+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Execu%C3%A7%C3%A3o+de+T%C3%ADtulo+Extrajudicial+-+SISBAJUD+-+Audi%C3%AAncia+P%C3%B3s+Penhora+-+EXECUTADO.docx/022c63a6-e3c6-dd62-160e-a7f1ff7d197e

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. INTIMAÇÃO de que:
1.1. Houve o bloqueio de valores realizado em sua conta bancária, conforme decisão anexa;
1.2. Há a possibilidade de se manifestar sobre a impenhorabilidade, irregularidade ou excesso de valores bloqueados (art. 854, §§ 2º e 3º, CPC), no prazo de 5 (cinco) dias úteis, a contar da data do recebimento desta intimação (Enunciado 13, Fonaje);
1.3. Não apresentada a manifestação - ou, caso apresentada, seja rejeitada pelo(a) Juiz(a) -, a indisponibilidade será convertida em penhora sem necessidade de lavratura de termo de penhora, sendo os valores bloqueados transferidos para uma conta judicial (Enunciado 140, Fonaje).
2. INTIMAÇÃO a participar da $audienciaTipo designada nos termos do art. 53 da Lei nº 9.099/1995
Data e Hora: $audienciaDataHora
Modalidade: $audienciaModalidade
3. ADVERTÊNCIA de que:
3.1. Nesta audiência, haverá a oportunidade de oferecer resposta à execução por meio de embargos, a respeito de alguma irregularidade na execução (art. 53, § 1º, Lei nº 9.099/1995);
3.2. O não comparecimento à audiência ocasionará a continuação da execução.
EM CASO DE AUDIÊNCIA NA MODALIDADE VIRTUAL, DEVE PROCEDER À:
4. INDAGAÇÃO à parte se possui estrutura técnica (celular ou computador com internet) para a participação, conforme instruções ao final deste documento.
PODERÁ PARTICIPAR DA AUDIÊNCIA VIRTUAL DE FORMA TELEPRESENCIAL: (    ) SIM (    ) NÃO
IMPORTANTE:
a) Sendo inviável tecnicamente a participação em audiência telepresencial, deve informar imediatamente a situação ao(à) Oficial(a) de Justiça cumpridor(a) da diligência ou à Secretaria da Unidade Judiciária deprecada, que orientará a respeito da possibilidade de disponibilização de sala equipada para realização da audiência por videoconferência em sua sede, na data e hora marcadas, devendo comparecer com antecedência mínima de 30 (trinta) minutos e levar um documento de identificação com foto;
b) Se não puder participar da audiência marcada, deve entrar em contato antecipadamente com as Secretarias das Unidades Judiciárias Juizados deprecante ou deprecada e solicitar a remarcação.
5. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
INSTRUÇÕES PARA PARTICIPAÇÃO DE AUDIÊNCIA NA MODALIDADE VIRTUAL:
[cel] Acesso à sala de Audiência Virtual:
[cel] A audiência virtual será realizada em sala virtual por meio da internet pela plataforma Microsoft Teams. / a) pelo endereço eletrônico https://projudi.tjpr.jus.br/projudi/, opção "Consulta por Chave de Validação", inserindo a "Chave da audiência/identificadora" $audienciaChave / b) por meio de link $audienciaLink / c) por meio de QR Code informado, apontando a câmera do celular para a figura abaixo: / $audienciaQRCode
[cel] Formas de acesso:
[cel] a) celular smartphone: instalar o aplicativo Microsoft Teams (não há necessidade de criação de conta); / b) computador em navegador da internet. / Para mais informações, acesse os vídeos instrutivos nos links https://youtu.be/WnqoRcZ_jHg e https://youtu.be/H9FhN10uuRw
[cel] Orientações para a realização de Audiência Virtual: / Para mais informações, acesse o vídeo apontando a câmera do celular para a figura abaixo: / $qrCodeAudienciaConciliacaoJEC
[cel] 1) Encontre um local silencioso para participar da audiência; / 2) Esteja com um documento oficial de identificação com foto em mãos (RG, CNH, Passaporte, Carteira de Trabalho), o qual deverá ser apresentado durante a audiência; / 3) Verifique se o celular smartphone ou computador utilizado possui conexão estável à internet e condições adequadas de tráfego de dados para garantia da qualidade de som e imagem; / 4) Verifique se o dispositivo é equipado com câmera e microfone em devido funcionamento; / 5) Entre no link de acesso com antecedência mínima de 15 (quinze) minutos; / 6) Caso necessite que seja apresentado algum documento do processo durante a audiência, solicite ao(à) condutor(a) da audiência seu compartilhamento na tela; / 7) Em caso de depoimento ou interrogatório, a pessoa questionada deverá estar sozinha no ambiente, exceto quando se tratar de menor de idade, o qual deverá estar acompanhado do representante legal.
```

---

## 04.216 CARTA PRECATÓRIA - INTIMAÇÃO - Regularizar Representação - RECLAMANTE

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.216+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Regularizar+Representa%C3%A7%C3%A3o+-+RECLAMANTE.docx/c1520f56-7db1-884a-534c-57b75f12828d

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. INTIMAÇÃO para:
1.1. Procurar um(a) novo(a) advogado(a) ou solicitar defensor(a) dativo(a), tendo em vista que houve a revogação/renúncia (desistência) do(a) anterior;
1.2. Cumprir o determinado no item 1.1, bem como o teor do despacho, no prazo de 15 (quinze) dias úteis, a contar da data do recebimento desta intimação (Enunciado 13, Fonaje).
2. ADVERTÊNCIA de que:
2.1. Caso o valor da causa seja de até 20 (vinte) salários mínimos, o processo seguirá sem advogado(a), se novo(a) não for constituído(a);
2.2. Caso o valor da causa seja superior a 20 (vinte) salários mínimos - hipótese em que a presença de advogado(a) é obrigatória -, o processo será extinto se não houver o cumprimento da intimação no prazo (art. 76, § 1º, inc. I, CPC).
3. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 04.217 CARTA PRECATÓRIA - INTIMAÇÃO - Regularizar Representação - RECLAMADO

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.217+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Regularizar+Representa%C3%A7%C3%A3o+-+RECLAMADO.docx/fe50687f-cc1e-ab21-4a2d-0ec87df5d809

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. INTIMAÇÃO para:
1.1. Procurar um(a) novo(a) advogado(a) ou solicitar defensor(a) dativo(a), tendo em vista que houve a revogação/renúncia (desistência) do(a) anterior;
1.2. Cumprir o determinado no item 1.1, bem como o teor do despacho, no prazo de 15 (quinze) dias úteis, a contar da data do recebimento desta intimação (Enunciado 13, Fonaje).
2. ADVERTÊNCIA de que:
2.1. Caso o valor da causa seja de até 20 (vinte) salários mínimos, o processo seguirá sem advogado(a), se novo(a) não for constituído(a);
2.2. Caso o valor da causa seja superior a 20 (vinte) salários mínimos - hipótese em que a presença de advogado(a) é obrigatória -, o(a) reclamado(a) poderá ser considerado(a) revel, ou seja, que deixou de comparecer no processo para se defender, se não houver o cumprimento da intimação no prazo (art. 76, § 1º, inc. II, CPC; art. 20, Lei nº 9.099/1995).
3. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 04.218 CARTA PRECATÓRIA - INTIMAÇÃO - Prosseguimento - RECLAMANTE

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.218+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Prosseguimento+-+RECLAMANTE.docx/ead392aa-4311-922e-efaa-694998f09c19

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. INTIMAÇÃO para:
1.1. Dar prosseguimento ao processo, se ainda for do seu interesse;
1.2. Cumprir o determinado no item 1.1 no prazo de 5 (cinco) dias úteis, a contar da data do recebimento desta intimação (Enunciado 13, Fonaje).
2. ADVERTÊNCIA de que, se não houver manifestação no prazo, o processo poderá será extinto (art. 485, § 1º, CPC).
3. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 04.219 CARTA PRECATÓRIA - INTIMAÇÃO - Leilão

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.219+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Leil%C3%A3o+-+EXEQUENTE.docx/30ac2f20-eed4-21c1-d4d1-b0d56fca3552

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. INTIMAÇÃO sobre o leilão (tentativa de venda) do(s) bem(ns) penhorados no processo, que ficou marcado para as seguintes datas:
1º Leilão: dia XX/XX/XXXX, às XX:XX
2º Leilão: dia XX/XX/XXXX, às XX:XX
Segue manifestação do leiloeiro em anexo.
2. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 04.220 CARTA PRECATÓRIA - INTIMAÇÃO - Genérica

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.220+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Gen%C3%A9rica.docx/eb349c53-570c-138d-dc6f-f736caac9c91

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. INTIMAÇÃO para:
1.1. XXXX
2. ADVERTÊNCIA de que:
2.1. XXXX
3. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 04.221 CARTA PRECATÓRIA - PENHORA, AVALIAÇÃO e INTIMAÇÃO - Cumprimento de Sentença - RENAJUD

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.221+CARTA+PRECAT%C3%93RIA+-+PENHORA%2C+AVALIA%C3%87%C3%83O+e+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+RENAJUD.docx/9757c905-0c1b-b2c0-7b8d-be3842aeaf95

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. PENHORA sobre o(s) veículo(s) restrito(s) ao sistema Renajud e descrito(s) abaixo e/ou de tantos bens do(a) executado(a) quanto bastem para o pagamento do valor atualizado do débito (art. 831, CPC), conforme cálculo anexo, inclusive daqueles que integram sua residência ou o estabelecimento, quando esta for pessoa jurídica, (art. 836, § 1º, CPC), desde que não essenciais à habitabilidade (Enunciado 14, Fonaje) e passíveis de constrição judicial, lavrando-se o respectivo Auto de Penhora. Atente-se o(a) Sr(a). Oficial(a) para os bens eventualmente indicados pela parte exequente e à ordem de preferência prevista nos arts. 833, inc. II, e 835 do Código de Processo Civil.
Dados do veículo
Renavam: [inserir]
Marca/Modelo: [inserir]
Placa: [inserir]
Ano fabricação/modelo: [inserir]
Cor: [inserir]
2. ADVERTÊNCIA à parte executada de que:
2.1. Poderá indicar bens para serem penhorados (arts. 513 e 771 c/c art. 829, § 2º, CPC);
2.2. Considera-se conduta atentatória à dignidade da justiça dificultar ou embaraçar a realização da penhora (art. 774, CPC), sujeito à aplicação de multa de até 20% (vinte por cento) do valor atualizado do débito.
Feita a penhora, deverá proceder à:
3. INTIMAÇÃO do ato de penhora, e de que poderá apresentar impugnação à penhora, no prazo de 15 (quinze) dias úteis, contados de sua intimação  (art. 525, § 11, CPC).
4. AVALIAÇÃO dos bens penhorados e lavratura de laudo de vistoria, com a descrição de suas características e o estado em que se encontram, anexando-o ao Auto de Penhora (art. 872, CPC). Caso não possa proceder à avaliação por depender de conhecimentos especializados, deverá comunicar o Juízo para que seja nomeado avaliador (art. 870, parágrafo único, CPC).
5. CIENTIFICAÇÃO de que o(a) executado(a) fica como depositário(a) dos bens penhorados (arts. 838, inc. IV, e 840, CPC) e da responsabilidade cabível ao depositário infiel (art. 161, parágrafo único, CPC).
Não encontrando quaisquer bens penhoráveis, deverá descrever na certidão os que integram a residência ou o estabelecimento do(a) devedor(a) (art. 836, § 1º, CPC), bem como se existe outra pessoa instalada no local e possíveis informações a respeito.
6. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 04.222 CARTA PRECATÓRIA - PENHORA, AVALIAÇÃO e INTIMAÇÃO - Execução Extrajudicial - Veículo RENAJUD

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.222+CARTA+PRECAT%C3%93RIA+-+PENHORA%2C+AVALIA%C3%87%C3%83O+e+INTIMA%C3%87%C3%83O+-+Execu%C3%A7%C3%A3o+Extrajudicial+-+RENAJUD.docx/c3244e7a-1ed2-3c45-e9fe-1f302a3c72dc

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de  [**NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. PENHORA sobre o(s) veículo(s) restrito(s) ao sistema Renajud e descrito(s) abaixo e/ou de tantos bens do(a) executado(a) quanto bastem para o pagamento do valor atualizado do débito (art. 831, CPC), conforme cálculo anexo, inclusive daqueles que integram sua residência ou o estabelecimento, quando esta for pessoa jurídica, (art. 836, § 1º, CPC), desde que não essenciais à habitabilidade (Enunciado 14, Fonaje) e passíveis de constrição judicial, lavrando-se o respectivo Auto de Penhora. Atente-se o(a) Sr(a). Oficial(a) para os bens eventualmente indicados pela parte exequente e à ordem de preferência prevista nos arts. 833, inc. II, e 835 do Código de Processo Civil.
Dados do veículo
Renavam: [inserir]
Marca/Modelo: [inserir]
Placa: [inserir]
Ano fabricação/modelo: [inserir]
Cor: [inserir]
2. ADVERTÊNCIA à parte executada de que:
2.1. Poderá indicar bens para serem penhorados (arts. 513 e 771 c/c art. 829, § 2º, CPC);
2.2. Realizada a penhora de bens, será chamado(a) para comparecer a uma audiência de conciliação, quando poderá oferecer resposta à execução por meio de embargos (art. 53, Lei nº 9.099/1995);
2.3. Independentemente de penhora, poderá solicitar a realização de uma audiência de conciliação em qualquer fase do processo;
2.4. Considera-se conduta atentatória à dignidade da justiça dificultar ou embaraçar a realização da penhora (art. 774, CPC), sujeito à aplicação de multa de até 20% (vinte por cento) do valor atualizado do débito.
Feita a penhora, deverá proceder à:
3. AVALIAÇÃO dos bens penhorados e lavratura de laudo de vistoria, com a descrição de suas características e o estado em que se encontram, anexando-o ao Auto de Penhora (art. 872, CPC). Caso não possa proceder à avaliação por depender de conhecimentos especializados, deverá comunicar o Juízo para que seja nomeado avaliador (art. 870, parágrafo único, CPC).
4. CIENTIFICAÇÃO de que o(a) executado(a) fica como depositário(a) dos bens penhorados (arts. 838, inc. IV, e 840, CPC) e da responsabilidade cabível ao depositário infiel (art. 161, parágrafo único, CPC).
Não encontrando quaisquer bens penhoráveis, deverá descrever na certidão os que integram a residência ou o estabelecimento do(a) devedor(a) (art. 836, § 1º, CPC), bem como se existe outra pessoa instalada no local e possíveis informações a respeito.
5. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 04.223.001 CARTA PRECATÓRIA - PENHORA, AVALIAÇÃO e INTIMAÇÃO - Cumprimento de Sentença - Bens Genéricos

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.223.001+CARTA+PRECAT%C3%93RIA+-+PENHORA%2C+AVALIA%C3%87%C3%83O+e+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+Bens+Gen%C3%A9ricos/12094783-84a4-3196-5390-6569850b32e3

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. PENHORA sobre tantos bens do(a) executado(a) quanto bastem para o pagamento do valor atualizado do débito (art. 831, CPC), conforme cálculo anexo, inclusive daqueles que guarnecem a residência da parte executada ou o estabelecimento, quando esta for pessoa jurídica, (art. 836, § 1º, CPC), desde que não essenciais à habitabilidade (Enunciado 14, Fonaje) e passíveis de constrição judicial, lavrando-se o respectivo Auto de Penhora. Atente-se o(a) Sr(a). Oficial(a) para os bens eventualmente indicados pela parte exequente e à ordem de preferência prevista nos arts. 833, inc. II, e 835 do Código de Processo Civil.
2. ADVERTÊNCIA à parte executada de que:
2.1. Poderá indicar bens para serem penhorados (arts. 513 e 771 c/c art. 829, § 2º, CPC);
2.2. Considera-se conduta atentatória à dignidade da justiça dificultar ou embaraçar a realização da penhora (art. 774, CPC), sujeito à aplicação de multa de até 20% (vinte por cento) do valor atualizado do débito.
Feita a penhora, deverá proceder à:
3. INTIMAÇÃO do ato de penhora, e de que poderá apresentar impugnação à penhora, no prazo de 15 (quinze) dias úteis, contados de sua intimação (art. 525, § 11, CPC).
4. AVALIAÇÃO dos bens penhorados e lavratura de laudo de vistoria, com a descrição de suas características e o estado em que se encontram, anexando-o ao Auto de Penhora (art. 872, CPC). Caso não possa proceder à avaliação por depender de conhecimentos especializados, deverá comunicar o Juízo para que seja nomeado avaliador (art. 870, parágrafo único, CPC).
5. CIENTIFICAÇÃO de que o(a) executado(a) fica como depositário(a) dos bens penhorados (arts. 838, inc. IV, e 840, CPC) e da responsabilidade cabível ao depositário infiel (art. 161, parágrafo único, CPC).
Não encontrando quaisquer bens penhoráveis, deverá descrever na certidão os que integram a residência ou o estabelecimento do devedor (art. 836, § 1º, CPC), bem como se existe outra pessoa instalada no local e possíveis informações a respeito.
6. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 04.223.002 CARTA PRECATÓRIA - PENHORA, AVALIAÇÃO e INTIMAÇÃO - Cumprimento de Sentença - Bem Imóvel

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.223.002+CARTA+PRECAT%C3%93RIA+-+PENHORA%2C+AVALIA%C3%87%C3%83O+e+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+Bem+Im%C3%B3vel.docx/5cf6836b-afc5-bb05-a97a-b84e15adbe89

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. PENHORA do imóvel de matrícula nº XXXXXX, registrado no Xº Serviço de Registro de Imóveis da Comarca de XXXXXXX, e de propriedade de $parteSelecionadaDadosBasicos, lavrando-se o respectivo Auto de Penhora.
2. ADVERTÊNCIA à parte executada de que considera-se conduta atentatória à dignidade da justiça dificultar ou embaraçar a realização da penhora (art. 774, CPC), sujeito à aplicação de multa de até 20% (vinte por cento) do valor atualizado do débito.
Feita a penhora, deverá proceder à:
3. INTIMAÇÃO do ato de penhora e de que poderá apresentar impugnação à penhora, no prazo de 15 (quinze) dias úteis, contados de sua intimação (art. 525, § 11, CPC).
3.1. Recaindo a penhora sobre bem imóvel ou direito real sobre imóvel, e sendo o(a) executado(a) casado(a), o Sr(a). Oficial(a) deverá também INTIMAR o(a) CÔNJUGE deste(a), exceto se forem casados em regime de separação absoluta de bens (art. 842, CPC).
4. AVALIAÇÃO dos bens penhorados e lavratura de laudo de vistoria, com a descrição de suas características e o estado em que se encontram, anexando-o ao Auto de Penhora (art. 872, CPC). Caso não possa proceder à avaliação por depender de conhecimentos especializados, deverá comunicar o Juízo para que seja nomeado avaliador (art. 870, parágrafo único, CPC).
5. CIENTIFICAÇÃO de que o(a) executado(a) fica como depositário(a) do(s) bem(ns) penhorado(s) (arts. 838, inc. IV, e 840, CPC) e da responsabilidade cabível ao depositário infiel (art. 161, parágrafo único, CPC).
Não encontrando quaisquer bens penhoráveis, deverá descrever na certidão os que guarnecem a residência ou o estabelecimento do devedor (art. 836, § 1º, CPC), bem como se existe outra pessoa instalada no local e possíveis informações a respeito.
6. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 04.224.001 CARTA PRECATÓRIA - PENHORA e AVALIAÇÃO - Execução de Título Extrajudicial - Bens Genéricos

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.224.001+CARTA+PRECAT%C3%93RIA+-+PENHORA+e+AVALIA%C3%87%C3%83O+-+Execu%C3%A7%C3%A3o+de+T%C3%ADtulo+Extrajudicial+-+Bens+Gen%C3%A9ricos/cd42f24a-9703-21c6-9a81-268aff484960

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. PENHORA sobre tantos bens do(a) executado(a) quanto bastem para o pagamento do valor atualizado do débito (art. 831, CPC), conforme cálculo anexo, inclusive daqueles que integram a residência da parte executada ou o estabelecimento, quando esta for pessoa jurídica, (art. 836, § 1º, CPC), desde que não essenciais à habitabilidade (Enunciado 14, Fonaje) e passíveis de constrição judicial, lavrando-se o respectivo Auto de Penhora. Atente-se o(a) Sr(a). Oficial(a) para os bens eventualmente indicados pela parte exequente e à ordem de preferência prevista nos arts. 833, inc. II, e 835 do Código de Processo Civil.
2. ADVERTÊNCIA à parte executada de que:
2.1. Poderá indicar bens para serem penhorados (arts. 513 e 771 c/c art. 829, § 2º, CPC);
2.2. Realizada a penhora de bens, será chamado(a) para comparecer a uma audiência de conciliação, quando poderá oferecer resposta à execução por meio de embargos (art. 53, Lei nº 9.099/1995);
2.3. Independentemente de penhora, poderá solicitar a realização de uma audiência de conciliação em qualquer fase do processo;
2.4. Considera-se conduta atentatória à dignidade da justiça dificultar ou embaraçar a realização da penhora (art. 774, CPC), sujeito à aplicação de multa de até 20% (vinte por cento) do valor atualizado do débito.
Feita a penhora, deverá proceder à:
3. AVALIAÇÃO dos bens penhorados e lavratura de laudo de vistoria, com a descrição de suas características e o estado em que se encontram, anexando-o ao Auto de Penhora (art. 872, CPC). Caso não possa proceder à avaliação por depender de conhecimentos especializados, deverá comunicar o Juízo para que seja nomeado avaliador (art. 870, parágrafo único, CPC).
4. CIENTIFICAÇÃO de que o(a) executado(a) fica como depositário(a) dos bens penhorados (arts. 838, inc. IV, e 840, CPC) e da responsabilidade cabível ao depositário infiel (art. 161, parágrafo único, CPC).
Não encontrando quaisquer bens penhoráveis, deverá descrever na certidão os que integram a residência ou o estabelecimento do devedor (art. 836, § 1º, CPC), bem como se existe outra pessoa instalada no local e possíveis informações a respeito.
5. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 04.224.002 CARTA PRECATÓRIA - PENHORA e AVALIAÇÃO - Execução de Título Extrajudicial - Bem Imóvel

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.224.002+CARTA+PRECAT%C3%93RIA+-+PENHORA+e+AVALIA%C3%87%C3%83O+-+Execu%C3%A7%C3%A3o+de+T%C3%ADtulo+Extrajudicial+-+Bem+Im%C3%B3vel.docx/9b6801b4-c854-4a54-cb9f-6b936a4cf401

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. PENHORA do imóvel de matrícula nº XXXXXX, registrado no Xº Serviço de Registro de Imóveis da Comarca de XXXXXXX, e de propriedade de $parteSelecionadaDadosBasicos, lavrando-se o respectivo Auto de Penhora.
2. ADVERTÊNCIA à parte executada de que:
2.1. Realizada a penhora de bens, será chamado(a) para comparecer a uma audiência de conciliação, quando poderá oferecer resposta à execução por meio de embargos (art. 53, Lei nº 9.099/1995);
2.2. Independentemente de penhora, poderá solicitar a realização de uma audiência de conciliação em qualquer fase do processo;
2.3. Considera-se conduta atentatória à dignidade da justiça dificultar ou embaraçar a realização da penhora (art. 774, CPC), sujeito à aplicação de multa de até 20% (vinte por cento) do valor atualizado do débito.
Feita a penhora, deverá proceder à:
3. AVALIAÇÃO dos bens penhorados e lavratura de laudo de vistoria, com a descrição de suas características e o estado em que se encontram, anexando-o ao Auto de Penhora (art. 872, CPC). Caso não possa proceder à avaliação por depender de conhecimentos especializados, deverá comunicar o Juízo para que seja nomeado avaliador (art. 870, parágrafo único, CPC).
4. CIENTIFICAÇÃO de que o(a) executado(a) fica como depositário(a) do(s) bem(ns) penhorado(s) (arts. 838, inc. IV, e 840, CPC) e da responsabilidade cabível ao depositário infiel (art. 161, parágrafo único, CPC).
Não encontrando quaisquer bens penhoráveis, deverá descrever na certidão os que guarnecem a residência ou o estabelecimento do devedor (art. 836, § 1º, CPC), bem como se existe outra pessoa instalada no local e possíveis informações a respeito.
5. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar àt Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 04.225 CARTA PRECATÓRIA - INTIMAÇÃO - Cumprimento de Sentença - Bloqueio SISBAJUD

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.225+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+Bloqueio+SISBAJUD.docx/abd35b2c-4e7d-7fcb-3129-0beb3b175bcc

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. INTIMAÇÃO de que:
1.1. Houve o bloqueio de valores realizado em sua conta bancária, conforme decisão anexa;
1.2. Há a possibilidade de se manifestar sobre a impenhorabilidade, irregularidade ou excesso de valores bloqueados (art. 854, §§ 2º e 3º, CPC), no prazo de 5 (cinco) dias úteis, a contar da data do recebimento desta intimação (Enunciado 13, Fonaje);
1.3. Não apresentada a manifestação - ou, caso apresentada, seja rejeitada pelo(a) Juiz(a) -, a indisponibilidade será convertida em penhora sem necessidade de lavratura de termo de penhora, sendo os valores bloqueados transferidos para uma conta judicial (Enunciado 140, Fonaje);
1.4. Convertida a indisponibilidade em penhora, poderá apresentar impugnação à penhora, no prazo de 15 (quinze) dias úteis, contados de sua intimação (art. 525, § 11, CPC).
2. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 04.226 CARTA PRECATÓRIA - INTIMAÇÃO - Cumprimento de Sentença - Penhora no Rosto dos Autos

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.226+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+Penhora+no+Rosto+dos+Autos.docx/398505eb-dfaa-5580-b457-97a165e3189e

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. INTIMAÇÃO de que:
1.1. Houve a penhora, conforme decisão e Termo de Penhora anexos, realizada NO ROSTO DOS AUTOS de nº XXXXXXX-XX.XXXX.X.XX.XXXX, em trâmite na XXª Vara de XXX da Comarca de Xxxxx, no valor de R$ XXX,XX (xxxx reais e xxxxxxxx centavos) sobre crédito a ser recebido naquele processo (art. 860, CPC);
1.2. Poderá apresentar impugnação à penhora, no prazo de 15 (quinze) dias úteis, contados de sua intimação (art. 525, § 11, CPC).
2. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 04.227 CARTA PRECATÓRIA - INTIMAÇÃO e AVALIAÇÃO - Cumprimento de Sentença - Penhora de Bem Imóvel

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.227+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+e+AVALIA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+Penhora+de+Bem+Im%C3%B3vel.docx/51929204-b631-b53d-d5e9-49d3adfc61c9

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. INTIMAÇÃO de que:
1.1. Houve a penhora, conforme decisão e Termo de Penhora anexos, do imóvel de matrícula nº XXXXXX, registrado no Xº Serviço de Registro de Imóveis da Comarca de XXXXXXX, e de propriedade de $parteSelecionadaDadosBasicos;
1.2. Recaindo a penhora sobre bem imóvel ou direito real sobre imóvel, e sendo o(a) executado(a) casado(a), o Sr(a). Oficial(a) deverá também INTIMAR o(a) CÔNJUGE deste(a), exceto se forem casados em regime de separação absoluta de bens (art. 842, CPC);
1.3. Poderá apresentar impugnação à penhora, no prazo de 15 (quinze) dias úteis, contados de sua intimação (art. 525, § 11, CPC).
2. CIENTIFICAÇÃO de que o(a) executado(a) fica como depositário(a) do(s) bem(ns) penhorado(s) (arts. 838, inc. IV, e 840, CPC) e da responsabilidade cabível ao depositário infiel (art. 161, parágrafo único, CPC).
3. AVALIAÇÃO dos bem(ns) penhorado(s) e lavratura de laudo de vistoria, com a descrição de suas características e o estado em que se encontram (art. 872, CPC). Caso não possa proceder à avaliação por depender de conhecimentos especializados, deverá comunicar o Juízo para que seja nomeado avaliador (art. 870, parágrafo único, CPC).
4. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 04.228 CARTA PRECATÓRIA - INTIMAÇÃO, AVALIAÇÃO e DEPÓSITO - Cumprimento de Sentença - Penhora de Veículo por termo

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.228+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O%2C+AVALIA%C3%87%C3%83O+e+DEP%C3%93SITO+-+Cumprimento+de+Senten%C3%A7a+-+Penhora+de+Ve%C3%ADculo+por+termo.docx/699eb479-757b-c5c8-b240-fec9b6ff05a2

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. INTIMAÇÃO:
1.1. Da penhora realizada sobre o(s) veículo(s) restrito(s) no sistema Renajud e descrito abaixo, conforme Termo de Penhora em anexo (art. 845, § 1º, CPC), vez que não houve pagamento voluntário do valor da condenação (art. 52, Lei nº 9.099/1995 c/c art. 525, CPC);
1.2. De que poderá apresentar impugnação à penhora, no prazo de 15 (quinze) dias úteis, contados de sua intimação (art. 525, § 11, CPC).
Dados do veículo
Renavam: [inserir]
Marca/Modelo: [inserir]
Placa: [inserir]
Ano fabricação/modelo: [inserir]
Cor: [inserir]
2. AVALIAÇÃO dos bens penhorados e lavratura de laudo de vistoria, com a descrição de suas características e o estado em que se encontram (art. 872, CPC). Caso não possa proceder à avaliação por depender de conhecimentos especializados, deverá comunicar o Juízo para que seja nomeado avaliador (art. 870, parágrafo único, CPC).
3. CIENTIFICAÇÃO de que o(a) executado(a) fica como depositário(a) dos bens penhorados (arts. 838, inc. IV, e 840, CPC) e da responsabilidade cabível ao depositário infiel (art. 161, parágrafo único, CPC).
4. ADVERTÊNCIA à parte executada de que considera-se conduta atentatória à dignidade da justiça resistir injustificadamente às ordens judiciais (art. 774, CPC), sujeito à aplicação de multa de até 20% (vinte por cento) do valor atualizado do débito.
5. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 04.229 CARTA PRECATÓRIA - REMOÇÃO, AVALIAÇÃO e DEPÓSITO - Veículo Penhorado

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.229+CARTA+PRECAT%C3%93RIA+-+REMO%C3%87%C3%83O%2C+AVALIA%C3%87%C3%83O+e+DEP%C3%93SITO+-+Ve%C3%ADculo+Penhorado.docx/b466ba2d-e4db-9fec-b35e-50b0e9c96ea6

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. REMOÇÃO do(s) veículo(s) penhorado(s) descrito(s) abaixo, e destiná-lo(s) para o local de guarda de veículos removidos do leiloeiro público designado por este Juízo, nomeando-o como depositário judicial.
1.1. Cientificar o(a) executado(a) de que é responsável pela despesa decorrente da remoção do(s) bem(ns);
1.2. Cientificar o(a) executado(a) de que é responsável pela despesa decorrente da guarda e conservação do(s) bem(ns);
1.3. Caso o valor devido pelo(a) executado(a) for inferior ao valor da arrematação, as despesas decorrentes da remoção e armazenagem poderão ser descontadas do produto da arrematação.
Dados do veículo
Renavam: [inserir]
Marca/Modelo: [inserir]
Placa: [inserir]
Ano fabricação/modelo: [inserir]
Cor: [inserir]
2. CIENTIFICAÇÃO do(a) executado(a) da determinação de leilão judicial do(s) veículo(s) penhorado(s) (art. 889, inc. I, CPC).
3. ADVERTÊNCIA à parte executada de que considera-se conduta atentatória à dignidade da justiça resistir injustificadamente às ordens judiciais (art. 774, CPC), sujeito à aplicação de multa de até 20% (vinte por cento) do valor atualizado do débito.
4. AVALIAÇÃO do(s) veículo(s) removido(s) e lavratura de laudo de vistoria, com a descrição de suas características e o estado em que se encontram (art. 872, CPC). Caso não possa proceder à avaliação por depender de conhecimentos especializados, deverá comunicar o Juízo para que seja nomeado avaliador (art. 870, parágrafo único, CPC).
5. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 04.230 CARTA PRECATÓRIA - INTIMAÇÃO - Impugnação à Contestação

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.230+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Impugna%C3%A7%C3%A3o+%C3%A0+Contesta%C3%A7%C3%A3o.docx/e8a16329-895f-210b-c607-82499a7660af

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. INTIMAÇÃO para:
1.1. Apresentar impugnação à contestação (isto é, manifestar-se sobre a defesa apresentada pela parte ré), se houver interesse;
1.2. Cumprir o determinado no item 1.1 no prazo de 15 (quinze) dias úteis, a contar da data do recebimento desta intimação (Enunciado 13, Fonaje).
2. ADVERTÊNCIA de que o processo seguirá normalmente, caso não haja manifestação.
3. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 04.231 CARTA PRECATÓRIA - CONDUÇÃO - Audiência de Instrução e Julgamento - TESTEMUNHA

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.231+CARTA+PRECAT%C3%93RIA+-+CONDU%C3%87%C3%83O+-+Audi%C3%AAncia+de+Instru%C3%A7%C3%A3o+e+Julgamento+-+TESTEMUNHA.docx/8d7eb4a8-e682-3b3d-2c14-17d10b6752f3

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. CONDUÇÃO COERCITIVA para participar da $audienciaTipo designada
Data e Hora: $audienciaDataHora
Modalidade: $audienciaModalidade
2. ADVERTÊNCIA de que o(a) Juiz(a) poderá aplicar multa à testemunha faltosa, sem prejuízo de processo penal por crime de desobediência, e condená-la ao pagamento das custas da diligência do(a) Oficial(a) de Justiça.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
INSTRUÇÕES PARA PARTICIPAÇÃO DE AUDIÊNCIA NA MODALIDADE VIRTUAL:
[cel] Acesso à sala de Audiência Virtual:
[cel] A audiência virtual será realizada em sala virtual por meio da internet pela plataforma Microsoft Teams. / a) pelo endereço eletrônico https://projudi.tjpr.jus.br/projudi/, opção "Consulta por Chave de Validação", inserindo a "Chave da audiência/identificadora" $audienciaChave / b) por meio de link $audienciaLink / c) por meio de QR Code informado, apontando a câmera do celular para a figura abaixo: / $audienciaQRCode
[cel] Formas de acesso:
[cel] a) celular smartphone: instalar o aplicativo Microsoft Teams (não há necessidade de criação de conta); / b) computador em navegador da internet. / Para mais informações, acesse os vídeos instrutivos nos links https://youtu.be/WnqoRcZ_jHg e https://youtu.be/H9FhN10uuRw
[cel] Orientações para a realização de Audiência Virtual:
[cel] 1) Encontre um local silencioso para participar da audiência; / 2) Esteja com um documento oficial de identificação com foto em mãos (RG, CNH, Passaporte, Carteira de Trabalho), o qual deverá ser apresentado durante a audiência; / 3) Verifique se o celular smartphone ou computador utilizado possui conexão estável à internet e condições adequadas de tráfego de dados para garantia da qualidade de som e imagem; / 4) Verifique se o dispositivo é equipado com câmera e microfone em devido funcionamento; / 5) Entre no link de acesso com antecedência mínima de 15 (quinze) minutos; / 6) Caso necessite que seja apresentado algum documento do processo durante a audiência, solicite ao(à) condutor(a) da audiência seu compartilhamento na tela; / 7) Em caso de depoimento ou interrogatório, a pessoa questionada deverá estar sozinha no ambiente, exceto quando se tratar de menor de idade, o qual deverá estar acompanhado do representante legal.
```

---

## 04.232 CARTA PRECATÓRIA - INTIMAÇÃO - Sentença de Extinção - Condenação Custas (art. 51) - RECLAMANTE

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.232+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Senten%C3%A7a+de+Extin%C3%A7%C3%A3o+-+Condena%C3%A7%C3%A3o+Custas+%28art.+51%29+-+RECLAMANTE.docx/2012c535-7fdc-0d8c-3c0b-6af3d12467b1

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. INTIMAÇÃO sobre:
1.1. O conteúdo da sentença de extinção (em anexo) dada pelo(a) Juiz(a) no processo acima indicado, em razão do não comparecimento à audiência (art. 51, Lei nº 9.099/1995);
1.2. A possibilidade de recorrer, no prazo de 10 (dez) dias úteis, a contar da data de recebimento desta intimação (Enunciado 13, Fonaje), por meio de advogado(a) e efetuando o pagamento das custas recursais, exceto nos casos de Gratuidade da Justiça (arts. 41 e 42, Lei nº 9.099/1995; Lei nº 18.413/2014).
2. ADVERTÊNCIA de que:
2.1. São devidas custas processuais em razão da extinção do processo motivada pelo não comparecimento do autor à audiência;
2.2. Após o trânsito em julgado (ou seja, quando não couber mais recurso e a sentença não puder mais ser alterada), a Secretaria do Juizado emitirá as guias e notificará o(a) autor(a) para efetuar o pagamento das custas, no prazo de 15 (quinze) dias (art. 25, Instrução Normativa TJPR nº 01/2015).
3. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 04.233 CARTA PRECATÓRIA - INTIMAÇÃO - Sentença de Homologação

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.233+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Senten%C3%A7a+de+Homologa%C3%A7%C3%A3o.docx/0fd4c7fd-e503-f027-1c22-f5400003d243

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. INTIMAÇÃO sobre o conteúdo da sentença de homologação do acordo (em anexo) aceito pelo(a) Juiz(a) no processo acima indicado.
2. ADVERTÊNCIA de que:
2.1. O processo será arquivado;
2.2. Em caso de não cumprimento do acordo, poderá ser solicitado seu desarquivamento e o cumprimento judicial pelo credor, sendo intimado o devedor executado para pagar o débito.
3. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 04.234 CARTA PRECATÓRIA - INTIMAÇÃO - Contrarrazões - Recurso Inominado

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.234+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Contrarraz%C3%B5es+-+Recurso+Inominado.docx/31e1e52f-b15a-4a18-c37f-1d3feb4377cc

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. INTIMAÇÃO de que houve apresentação de recurso contra a sentença, pela parte contrária.
1.1. Se houver interesse, poderá apresentar resposta ao recurso (contrarrazões) interposto pela parte contrária;
1.2. Caso decida apresentar resposta ao recurso, deverá constituir advogado(a) (art. 41, § 2º, Lei nº 9.099/1995);
1.3. O prazo para cumprir o determinado no item 1.1 será de 10 (dez) dias úteis, a contar da data do recebimento desta intimação (Enunciado 13, Fonaje).
2. ADVERTÊNCIA de que, apresentada ou não a resposta ao recurso, o processo seguirá para análise da Turma Recursal.
3. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 04.235 CARTA PRECATÓRIA - CITAÇÃO e INTIMAÇÃO - Contrarrazões - Petição inicial indeferida

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894920/04.235+CARTA+PRECAT%C3%93RIA+-+CITA%C3%87%C3%83O+e+INTIMA%C3%87%C3%83O+-+Contrarraz%C3%B5es+-+Peti%C3%A7%C3%A3o+inicial+indeferida.docx/92ef89c5-641f-eb1d-d37d-73c3eff2cd25

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. CITAÇÃO sobre o PEDIDO INICIAL do processo.
2. INTIMAÇÃO de que esse pedido inicial não foi aceito pelo(a) Juiz(a), o que motivou a apresentação de recurso pela parte autora.
2.1. Se houver interesse, poderá apresentar resposta ao recurso (contrarrazões) interposto pela parte autora;
2.2. Caso decida apresentar resposta ao recurso, deverá constituir advogado(a) (art. 41, § 2º, Lei nº 9.099/1995);
2.3. O prazo para cumprir o determinado no item 2.1 será de 10 (dez) dias úteis, a contar da data do recebimento desta intimação (Enunciado 13, Fonaje).
3. ADVERTÊNCIA de que, apresentada ou não a resposta ao recurso, o processo seguirá para análise da Turma Recursal.
4. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 04.236 CARTA PRECATÓRIA - CITAÇÃO e INTIMAÇÃO - Audiência UNA - RECLAMADO

Arquivo: https://gesprijud.tjpr.jus.br/documents/d/gesprijud/04-236-carta-precatoria-citacao-e-intimacao-audiencia-una-reclamado

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial Cível de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. CITAÇÃO sobre o PEDIDO INICIAL do processo;
2. INTIMAÇÃO a participar da $audienciaTipo designada
Data e Hora: $audienciaDataHora
Modalidade: $audienciaModalidade
3. ADVERTÊNCIA de que:
3.1. Não participar da audiência e não justificar o motivo poderá ocasionar o julgamento do processo considerando verdadeiras as informações do(a) reclamante (art. 18, § 1º, Lei nº 9.099/1995);
3.2. Pessoa jurídica ou titular de firma individual poderá ser representado(a) por preposto credenciado, munido de carta de preposição com poderes para transigir (fazer acordo), sem haver necessidade de vínculo empregatício;
3.3. Trata-se de audiência una, ou seja, caso não seja obtida a conciliação entre as partes (acordo), a ação poderá ser julgada antecipadamente, se for o caso, ou então se procederá de imediato à fase de instrução e julgamento.
3.4. Nessa ocasião, o(a) reclamado(a) deverá oferecer contestação, escrita ou oral, sendo obrigatória a presença de advogado(a) nas causas de valor superior a 20 (vinte) salários mínimos (art. 9º, Lei nº 9099/95).
3.5. Ainda, nessa mesma oportunidade, as partes deverão trazer todas as provas em direito admitidas, inclusive testemunhas, as quais comparecerão na data acima indicada independentemente de intimação. Caso deseje que as testemunhas sejam intimadas, o pedido de intimação deverá ser apresentado à Secretaria no prazo mínimo de 5 (cinco) dias antes da realização da audiência (art. 34, § 1º, Lei nº 9.099/95).
3.6. Tratando-se de relação de consumo, adverte-se que poderá ser determinada a inversão do ônus da prova, conforme o art. 6º, VIII, do Código de Defesa do Consumidor.
EM CASO DE AUDIÊNCIA NA MODALIDADE VIRTUAL, DEVE PROCEDER À:
4. INDAGAÇÃO à parte se possui estrutura técnica (celular ou computador com internet) para a participação, conforme instruções ao final deste documento.
PODERÁ PARTICIPAR DA AUDIÊNCIA VIRTUAL DE FORMA TELEPRESENCIAL: (    ) SIM (    ) NÃO
IMPORTANTE:
a) Sendo inviável tecnicamente a participação em audiência telepresencial, deve informar imediatamente a situação ao(à) Oficial(a) de Justiça cumpridor(a) da diligência ou à Secretaria da Unidade Judiciária deprecada, que orientará a respeito da possibilidade de disponibilização de sala equipada para realização da audiência por videoconferência em sua sede, na data e hora marcadas, devendo comparecer com antecedência mínima de 30 (trinta) minutos e levar um documento de identificação com foto;
b) Se não puder participar da audiência marcada, deve entrar em contato antecipadamente com as Secretarias das Unidades Judiciárias Juizados deprecante ou deprecada e solicitar a remarcação.
5. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
INSTRUÇÕES PARA PARTICIPAÇÃO DE AUDIÊNCIA NA MODALIDADE VIRTUAL:
[cel] Acesso à sala de Audiência Virtual:
[cel] A audiência virtual será realizada em sala virtual por meio da internet pela plataforma Microsoft Teams. / a) pelo endereço eletrônico https://projudi.tjpr.jus.br/projudi/, opção "Consulta por Chave de Validação", inserindo a "Chave da audiência/identificadora" $audienciaChave / b) por meio de link $audienciaLink / c) por meio de QR Code informado, apontando a câmera do celular para a figura abaixo: / $audienciaQRCode
[cel] Formas de acesso:
[cel] a) celular smartphone: instalar o aplicativo Microsoft Teams (não há necessidade de criação de conta); / b) computador em navegador da internet. / Para mais informações, acesse os vídeos instrutivos nos links https://youtu.be/WnqoRcZ_jHg e https://youtu.be/H9FhN10uuRw
[cel] Orientações para a realização de Audiência Virtual: / Para mais informações, acesse o vídeo apontando a câmera do celular para a figura abaixo: / $qrCodeAudienciaConciliacaoJEC
[cel] 1) Encontre um local silencioso para participar da audiência; / 2) Esteja com um documento oficial de identificação com foto em mãos (RG, CNH, Passaporte, Carteira de Trabalho), o qual deverá ser apresentado durante a audiência; / 3) Verifique se o celular smartphone ou computador utilizado possui conexão estável à internet e condições adequadas de tráfego de dados para garantia da qualidade de som e imagem; / 4) Verifique se o dispositivo é equipado com câmera e microfone em devido funcionamento; / 5) Entre no link de acesso com antecedência mínima de 15 (quinze) minutos; / 6) Caso necessite que seja apresentado algum documento do processo durante a audiência, solicite ao(à) condutor(a) da audiência seu compartilhamento na tela; / 7) Em caso de depoimento ou interrogatório, a pessoa questionada deverá estar sozinha no ambiente, exceto quando se tratar de menor de idade, o qual deverá estar acompanhado do representante legal.
```
