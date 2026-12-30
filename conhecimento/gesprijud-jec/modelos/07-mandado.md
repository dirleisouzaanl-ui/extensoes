# 07. Mandado — modelos GESPRIJUD (Juizado Especial Cível)

- Tipo de cumprimento (PROJUDI): Mandado
- Tipo de documento: Mandado
- Fonte: https://gesprijud.tjpr.jus.br/quadros-de-modelos-projudi-juizados (coleta em 30/12/2026)
- Texto extraído dos arquivos .docx de consulta. `[cel]` marca conteúdo de célula de tabela; ` / ` separa parágrafos dentro da célula.
- A expedição real deve usar o modelo de mesmo nome no PROJUDI, que pode estar mais atualizado.

---

## TEMPLATE TEMPLATE - MANDADO - JECÍVEL

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/TEMPLATE+-+MANDADO+-+JEC%C3%8DVEL.docx/45396fbc-c58e-7296-e879-13cb46f2dc68

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
cumprimento preferencial por meio eletrônico
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à
1. CITAÇÃO/INTIMAÇÃO/NOTIFICAÇÃO/XXXXX para que xxxxxxxxx, no prazo de XX (xxxxx) dias úteis, a contar da data do recebimento desta comunicação (Enunciado 13, Fonaje).
X. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.200 MANDADO - Constatação

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.200+MANDADO+-+Constata%C3%A7%C3%A3o.docx/3a9abf95-2041-25bb-bc24-5b52567b25ed

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial de Justiça que proceda à AVERIGUAÇÃO/CONSTATAÇÃO, mediante lavratura de Auto, de eventual XXX.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.201 MANDADO - Remoção

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.201+MANDADO+-+Remo%C3%A7%C3%A3o.docx/f7944d9d-1e8e-bcbb-67c6-5ba6364764c7

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial de Justiça que proceda à REMOÇÃO do(s) seguinte(s) bem(ns): [INSERIR DESCRIÇÃO DO(S) BEM(NS)], no endereço (inserir endereço de cumprimento da remoção), depositando-o(s) junto à parte exequente.
Poderá o(a) Oficial de Justiça requerer autorização judicial para ordem de arrombamento e reforço policial, caso necessários para o efetivo cumprimento da remoção, observando-se as prerrogativas contidas no art. 212, § 2º, do Código de Processo Civil.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.202 MANDADO - CITAÇÃO - IDPJ

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.202+MANDADO+-+CITA%C3%87%C3%83O+-+IDPJ.docx/27fd495f-12ed-a135-9e6a-77156710b0f0

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
cumprimento preferencial por meio eletrônico
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
1. CITAÇÃO sobre o PEDIDO DE DESCONSIDERAÇÃO DA PERSONALIDADE JURÍDICA da pessoa jurídica requerida.
2. INTIMAÇÃO para que se manifeste, no prazo de 15 (quinze) dias úteis, a contar da data de recebimento desta intimação (Enunciado 13, Fonaje), apresentando suas razões e provas cabíveis.
3. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.203 MANDADO - CITAÇÃO - Execução de título extrajudicial

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.203+MANDADO+-+CITA%C3%87%C3%83O+-+Execu%C3%A7%C3%A3o+de+t%C3%ADtulo+extrajudicial.docx/4610cb10-49da-3cb1-ec95-e6a89c2438cd

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
cumprimento preferencial por meio eletrônico
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
1. CITAÇÃO da parte executada sobre o PEDIDO INICIAL do processo.
2. INTIMAÇÃO:
2.1. A pagar o valor de $processoCivelValorAcao, conforme cálculos em anexo, acrescido de correção monetária e juros moratórios até a data do efetivo pagamento;
2.2. Cumprir o determinado no item 2.1 no prazo de 3 (três) dias úteis, a contar da data do recebimento desta intimação (Enunciado 13, Fonaje).
3. ADVERTÊNCIA de que:
3.1. A dívida poderá ser parcelada em até 6 (seis) vezes, mediante depósito de 30% (trinta por cento) de entrada (art. 916, CPC);
3.2. O não pagamento voluntário ocasionará a penhora de bens;
3.3. Realizada a penhora de bens, o(a) devedor será chamado(a) para comparecer a uma audiência de conciliação, quando poderá oferecer resposta à execução por meio de embargos (art. 53, Lei nº 9.099/1995);
3.4. Independentemente de penhora, poderá solicitar a realização de uma audiência de conciliação em qualquer fase do processo.
4. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.204 MANDADO - CITAÇÃO e INTIMAÇÃO - Audiência Conciliação - RECLAMADO P. FÍSICA

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.204+MANDADO+-+CITA%C3%87%C3%83O+e+INTIMA%C3%87%C3%83O+-+Audi%C3%AAncia+-+RECLAMADO+P.+F%C3%8DSICA.docx/40571af3-8469-5c3c-f4e9-de95308aad36

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
cumprimento preferencial por meio eletrônico
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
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
a) Sendo inviável tecnicamente a participação em audiência telepresencial, deve comparecer presencialmente ao endereço informado no início deste documento, na data e hora marcadas, com antecedência mínima de 30 (trinta) minutos, levando um documento de identificação com foto;
b) Se não puder participar da audiência marcada, entre em contato antecipadamente com a Secretaria do Juizado e solicite a remarcação.
5. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
INSTRUÇÕES PARA PARTICIPAÇÃO DE AUDIÊNCIA NA MODALIDADE VIRTUAL:
[cel] Acesso à sala de Audiência Virtual:
[cel] A audiência virtual será realizada em sala virtual por meio da internet pela plataforma Microsoft Teams. / a) pelo endereço eletrônico https://projudi.tjpr.jus.br/projudi/, opção "Consulta por Chave de Validação", inserindo a "Chave da audiência/identificadora" $audienciaChave / b) por meio de link $audienciaLink / c) por meio de QR Code informado, apontando a câmera do celular para a figura abaixo: / $audienciaQRCode
[cel] Formas de acesso:
[cel] a) celular smartphone: instalar o aplicativo Microsoft Teams (não há necessidade de criação de conta); / b) computador em navegador da internet. / Para mais informações, acesse os vídeos instrutivos nos links https://youtu.be/WnqoRcZ_jHg e https://youtu.be/H9FhN10uuRw
[cel] Orientações para a realização de Audiência Virtual: / Para mais informações, acesse o vídeo apontando a câmera do celular para a figura abaixo: / $qrCodeAudienciaConciliacaoJEC
[cel] 1) Encontre um local silencioso para participar da audiência; / 2) Esteja com um documento oficial de identificação com foto em mãos (RG, CNH, Passaporte, Carteira de Trabalho), o qual deverá ser apresentado durante a audiência; / 3) Verifique se o celular smartphone ou computador utilizado possui conexão estável à internet e condições adequadas de tráfego de dados para garantia da qualidade de som e imagem; / 4) Verifique se o dispositivo é equipado com câmera e microfone em devido funcionamento; / 5) Entre no link de acesso com antecedência mínima de 15 (quinze) minutos; / 6) Caso necessite que seja apresentado algum documento do processo durante a audiência, solicite ao(à) condutor(a) da audiência seu compartilhamento na tela; / 7) Em caso de depoimento ou interrogatório, a pessoa questionada deverá estar sozinha no ambiente, exceto quando se tratar de menor de idade, o qual deverá estar acompanhado do representante legal.
```

---

## 07.205 MANDADO - CITAÇÃO e INTIMAÇÃO - Audiência Conciliação - RECLAMADO P. JURÍDICA

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.205+MANDADO+-+CITA%C3%87%C3%83O+e+INTIMA%C3%87%C3%83O+-+Audi%C3%AAncia+-+RECLAMADO+P.+JUR%C3%8DDICA.docx/62dbfb1e-436c-11fd-63e3-a8b12e707ff5

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
cumprimento preferencial por meio eletrônico
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
1. CITAÇÃO sobre o PEDIDO INICIAL do processo.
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
a) Sendo inviável tecnicamente a participação em audiência telepresencial, deve comparecer presencialmente ao endereço informado no início deste documento, na data e hora marcadas, com antecedência mínima de 30 (trinta) minutos, levando um documento de identificação com foto;
b) Se não puder participar da audiência marcada, entre em contato antecipadamente com a Secretaria do Juizado e solicite a remarcação.
5. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
INSTRUÇÕES PARA PARTICIPAÇÃO DE AUDIÊNCIA NA MODALIDADE VIRTUAL:
[cel] Acesso à sala de Audiência Virtual:
[cel] A audiência virtual será realizada em sala virtual por meio da internet pela plataforma Microsoft Teams. / a) pelo endereço eletrônico https://projudi.tjpr.jus.br/projudi/, opção "Consulta por Chave de Validação", inserindo a "Chave da audiência/identificadora" $audienciaChave / b) por meio de link $audienciaLink / c) por meio de QR Code informado, apontando a câmera do celular para a figura abaixo: / $audienciaQRCode
[cel] Formas de acesso:
[cel] a) celular smartphone: instalar o aplicativo Microsoft Teams (não há necessidade de criação de conta); / b) computador em navegador da internet. / Para mais informações, acesse os vídeos instrutivos nos links https://youtu.be/WnqoRcZ_jHg e https://youtu.be/H9FhN10uuRw
[cel] Orientações para a realização de Audiência Virtual: / Para mais informações, acesse o vídeo apontando a câmera do celular para a figura abaixo: / $qrCodeAudienciaConciliacaoJEC
[cel] 1) Encontre um local silencioso para participar da audiência; / 2) Esteja com um documento oficial de identificação com foto em mãos (RG, CNH, Passaporte, Carteira de Trabalho), o qual deverá ser apresentado durante a audiência; / 3) Verifique se o celular smartphone ou computador utilizado possui conexão estável à internet e condições adequadas de tráfego de dados para garantia da qualidade de som e imagem; / 4) Verifique se o dispositivo é equipado com câmera e microfone em devido funcionamento; / 5) Entre no link de acesso com antecedência mínima de 15 (quinze) minutos; / 6) Caso necessite que seja apresentado algum documento do processo durante a audiência, solicite ao(à) condutor(a) da audiência seu compartilhamento na tela; / 7) Em caso de depoimento ou interrogatório, a pessoa questionada deverá estar sozinha no ambiente, exceto quando se tratar de menor de idade, o qual deverá estar acompanhado do representante legal.
```

---

## 07.207 MANDADO - INTIMAÇÃO - Audiência Conciliação ou AIJ - RECLAMANTE

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.207+MANDADO+-+INTIMA%C3%87%C3%83O+-+Audi%C3%AAncia+-+RECLAMANTE.docx/90f7914c-2df3-e2b2-9b3c-3e3d225a9893

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
cumprimento preferencial por meio eletrônico
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
1. INTIMAÇÃO a participar da $audienciaTipo designada
Data e Hora: $audienciaDataHora
Modalidade: $audienciaModalidade
2. ADVERTÊNCIA de que o não comparecimento à audiência sem justificativa anterior ocasionará o arquivamento do processo e a cobrança de custas (Lei nº 18.413/2014).
EM CASO DE AUDIÊNCIA NA MODALIDADE VIRTUAL, DEVE PROCEDER À:
3. INDAGAÇÃO à parte se possui estrutura técnica (celular ou computador com internet) para a participação, conforme instruções ao final deste documento.
PODERÁ PARTICIPAR DA AUDIÊNCIA VIRTUAL DE FORMA TELEPRESENCIAL: (    ) SIM (    ) NÃO
IMPORTANTE:
a) Sendo inviável tecnicamente a participação em audiência telepresencial, deve comparecer presencialmente ao endereço informado no início deste documento, na data e hora marcadas, com antecedência mínima de 30 (trinta) minutos, levando um documento de identificação com foto;
b) Se não puder participar da audiência marcada, entre em contato antecipadamente com a Secretaria do Juizado e solicite a remarcação.
4. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
INSTRUÇÕES PARA PARTICIPAÇÃO DE AUDIÊNCIA NA MODALIDADE VIRTUAL:
[cel] Acesso à sala de Audiência Virtual:
[cel] A audiência virtual será realizada em sala virtual por meio da internet pela plataforma Microsoft Teams. / a) pelo endereço eletrônico https://projudi.tjpr.jus.br/projudi/, opção "Consulta por Chave de Validação", inserindo a "Chave da audiência/identificadora" $audienciaChave / b) por meio de link $audienciaLink / c) por meio de QR Code informado, apontando a câmera do celular para a figura abaixo: / $audienciaQRCode
[cel] Formas de acesso:
[cel] a) celular smartphone: instalar o aplicativo Microsoft Teams (não há necessidade de criação de conta); / b) computador em navegador da internet. / Para mais informações, acesse os vídeos instrutivos nos links https://youtu.be/WnqoRcZ_jHg e https://youtu.be/H9FhN10uuRw
[cel] Orientações para a realização de Audiência Virtual: / Para mais informações, acesse o vídeo apontando a câmera do celular para a figura abaixo: / $qrCodeAudienciaConciliacaoJEC
[cel] 1) Encontre um local silencioso para participar da audiência; / 2) Esteja com um documento oficial de identificação com foto em mãos (RG, CNH, Passaporte, Carteira de Trabalho), o qual deverá ser apresentado durante a audiência; / 3) Verifique se o celular smartphone ou computador utilizado possui conexão estável à internet e condições adequadas de tráfego de dados para garantia da qualidade de som e imagem; / 4) Verifique se o dispositivo é equipado com câmera e microfone em devido funcionamento; / 5) Entre no link de acesso com antecedência mínima de 15 (quinze) minutos; / 6) Caso necessite que seja apresentado algum documento do processo durante a audiência, solicite ao(à) condutor(a) da audiência seu compartilhamento na tela; / 7) Em caso de depoimento ou interrogatório, a pessoa questionada deverá estar sozinha no ambiente, exceto quando se tratar de menor de idade, o qual deverá estar acompanhado do representante legal.
```

---

## 07.208.001 MANDADO - INTIMAÇÃO - Audiência de Instrução e Julgamento - RECLAMADO

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.208.001+MANDADO+-+INTIMA%C3%87%C3%83O+-+Audi%C3%AAncia+de+Instru%C3%A7%C3%A3o+e+Julgamento+-+RECLAMADO/d0a1aaac-3358-aa52-483c-a161c701399b

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
cumprimento preferencial por meio eletrônico
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
1. INTIMAÇÃO a participar da $audienciaTipo designada
Data e Hora: $audienciaDataHora
Modalidade: $audienciaModalidade
2. ADVERTÊNCIA de que, em caso de não comparecimento na audiência sem justificativa, ocorrerá o julgamento do processo considerando verdadeiras as informações do(a) reclamante (art. 20, Lei nº 9.099/1995).
EM CASO DE AUDIÊNCIA NA MODALIDADE VIRTUAL, DEVE PROCEDER À:
3. INDAGAÇÃO à parte se possui estrutura técnica (celular ou computador com internet) para a participação, conforme instruções ao final deste documento.
PODERÁ PARTICIPAR DA AUDIÊNCIA VIRTUAL DE FORMA TELEPRESENCIAL: (    ) SIM (    ) NÃO
IMPORTANTE:
a) Sendo inviável tecnicamente a participação em audiência telepresencial, deve comparecer presencialmente ao endereço informado no início deste documento, na data e hora marcadas, com antecedência mínima de 30 (trinta) minutos, levando um documento de identificação com foto;
b) Se não puder participar da audiência marcada, entre em contato antecipadamente com a Secretaria do Juizado e solicite a remarcação.
4. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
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

## 07.208.002 MANDADO - INTIMAÇÃO - Audiência de Instrução e Julgamento - TESTEMUNHA

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.208.002+MANDADO+-+INTIMA%C3%87%C3%83O+-+Audi%C3%AAncia+de+Instru%C3%A7%C3%A3o+e+Julgamento+-+TESTEMUNHA.docx/78d37398-7822-f5c1-2285-89136c77939b

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
cumprimento preferencial por meio eletrônico
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
1. INTIMAÇÃO a participar da $audienciaTipo designada
Data e Hora: $audienciaDataHora
Modalidade: $audienciaModalidade
2. ADVERTÊNCIA de que:
2.1. Se verificada a ausência sem justificativa anterior, poderá pagar as despesas do adiamento da audiência (art. 455, § 5º, CPC);
2.2. Se verificada a ausência sem justificativa, será expedido mandado de condução coercitiva, para que o(a) Oficial(a) de Justiça lhe traga à audiência independentemente de sua vontade;
2.3. O(A) Juiz(a) poderá aplicar multa à testemunha faltosa, sem prejuízo de processo penal por crime de desobediência, e condená-la ao pagamento das custas da diligência do(a) Oficial(a) de Justiça.
EM CASO DE AUDIÊNCIA NA MODALIDADE VIRTUAL, DEVE PROCEDER À:
3. INDAGAÇÃO à parte se possui estrutura técnica (celular ou computador com internet) para a participação, conforme instruções ao final deste documento.
PODERÁ PARTICIPAR DA AUDIÊNCIA VIRTUAL DE FORMA TELEPRESENCIAL: (    ) SIM (    ) NÃO
IMPORTANTE:
a) Sendo inviável tecnicamente a participação em audiência telepresencial, deve comparecer presencialmente ao endereço informado no início deste documento, na data e hora marcadas, com antecedência mínima de 30 (trinta) minutos, levando um documento de identificação com foto;
b) Se não puder participar da audiência marcada, entre em contato antecipadamente com a Secretaria do Juizado e solicite a remarcação.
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

## 07.209 MANDADO - INTIMAÇÃO - Custas por não comparecimento em audiência – RECLAMANTE

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.209+MANDADO+-+INTIMA%C3%87%C3%83O+-+Custas+por+n%C3%A3o+comparecimento+em+audi%C3%AAncia+-+RECLAMANTE.docx/98c90644-e345-1724-0e08-b94ef106ec2c

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
cumprimento preferencial por meio eletrônico
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
1. INTIMAÇÃO para:
1.1. Efetuar o pagamento das custas pelo não comparecimento à audiência;
1.2. Cumprir o determinado no item 1.1 no prazo correspondente à data do vencimento da guia de recolhimento de custas em anexo.
2. ADVERTÊNCIA de que, caso não haja o pagamento da guia de custas dentro do prazo, o valor será levado a protesto em cartório, sem prejuízo da inclusão do nome nos órgãos de proteção ao crédito (SPC/SERASA).
3. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.210 MANDADO - INTIMAÇÃO - Decisão Liminar

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.210+MANDADO+-+INTIMA%C3%87%C3%83O+-+Decis%C3%A3o+Liminar.docx/aaddba90-4dcc-233b-4f2d-455ce648d0da

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
cumprimento preferencial por meio eletrônico
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
1. INTIMAÇÃO sobre:
1.1. A decisão (em anexo) dada pelo(a) Juiz(a) no processo acima indicado, que determinou: (inserir o conteúdo da decisão);
1.2. O prazo de xx (xxxxxx) dias/meses para cumprir a decisão, a contar da data do recebimento desta intimação (Enunciado 13, Fonaje).
2. ADVERTÊNCIA de que, se não houver o cumprimento da decisão no prazo, (descrever consequência).
3. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.211 MANDADO - INTIMAÇÃO - Sentença - RECLAMADO

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.211+MANDADO+-+INTIMA%C3%87%C3%83O+-+Senten%C3%A7a+-+RECLAMADO.docx/de131eb0-1e2d-207d-1dc2-3377aaeea6b5

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
cumprimento preferencial por meio eletrônico
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
1. INTIMAÇÃO sobre:
1.1. O conteúdo da sentença (em anexo) dada pelo(a) Juiz(a) no processo acima indicado;
1.2. A possibilidade de recorrer, no prazo de 10 (dez) dias úteis, a contar da data de recebimento desta intimação (Enunciado 13, Fonaje), por meio de advogado(a) e efetuando o pagamento das custas recursais, exceto nos casos de Gratuidade da Justiça (arts. 41 e 42, Lei nº 9.099/1995; Lei nº 18.413/2014).
2. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.212 MANDADO - INTIMAÇÃO - Sentença - RECLAMANTE

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.212+MANDADO+-+INTIMA%C3%87%C3%83O+-+Senten%C3%A7a+-+RECLAMANTE.docx/d967678e-8714-0bef-cddb-72a8dbb75793

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
cumprimento preferencial por meio eletrônico
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
1. INTIMAÇÃO sobre:
1.1. O conteúdo da sentença (em anexo) dada pelo(a) Juiz(a) no processo acima indicado;
1.2. A possibilidade de recorrer, no prazo de 10 (dez) dias úteis, a contar da data de recebimento desta intimação (Enunciado 13, Fonaje), por meio de advogado(a) e efetuando o pagamento das custas recursais, exceto nos casos de Gratuidade da Justiça (arts. 41 e 42, Lei nº 9.099/1995; Lei nº 18.413/2014).
2. ADVERTÊNCIA de que o decidido em sentença apenas terá seu cumprimento iniciado caso quem ganhou a causa (parte exequente) requeira sua execução.
3. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.213 MANDADO - INTIMAÇÃO - Cumprimento de Sentença - RECLAMANTE

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.213+MANDADO+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+RECLAMANTE.docx/8d15463a-071a-f22c-7a5c-238e975eba42

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
cumprimento preferencial por meio eletrônico
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
1. INTIMAÇÃO para:
1.1. Entrar em contato com a Secretaria do Juizado para dizer se pretende dar continuidade ao processo com a execução da sentença;
1.2. Cumprir o determinado no item 1.1 no prazo de 15 (quinze) dias úteis, a contar da data do recebimento desta intimação (Enunciado 13, Fonaje).
2. ADVERTÊNCIA de que, caso não se manifeste no prazo, o processo será arquivado.
3. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.214 MANDADO - INTIMAÇÃO - Cumprimento de Sentença - RECLAMADO

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.214+MANDADO+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+RECLAMADO.docx/805c6e00-8e18-e722-f729-cc5e8501d7da

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
cumprimento preferencial por meio eletrônico
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
1. INTIMAÇÃO para:
1.1. Efetuar o pagamento do valor da condenação de $processoCivelValorAcao, conforme cálculos em anexo, acrescido de correção monetária e juros moratórios até a data do efetivo pagamento;
1.2. Cumprir o determinado no item 1.1 no prazo de 15 (quinze) dias úteis, a contar da data do recebimento desta intimação (Enunciado 13, Fonaje).
2. ADVERTÊNCIA de que:
2.1. Se não ocorrer o pagamento no prazo, haverá o acréscimo de 10% (dez por cento) de multa sobre o valor atualizado da condenação;
2.2. O não pagamento voluntário ocasionará a penhora de bens;
2.3. Poderá apresentar impugnação à execução, no prazo de 15 (quinze) dias úteis, independentemente de penhora ou nova intimação, contados a partir do final do prazo para pagamento (art. 52, Lei nº 9.099/1995 c/c art. 525, CPC).
3. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.215.001 MANDADO - INTIMAÇÃO - Execução de Título Extrajudicial - Audiência Pós Penhora - EXECUTADO

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.215.001+MANDADO+-+INTIMA%C3%87%C3%83O+-+Execu%C3%A7%C3%A3o+de+T%C3%ADtulo+Extrajudicial+-+Audi%C3%AAncia+P%C3%B3s+Penhora+-+EXECUTADO/d4213bec-8150-886c-c7c4-39232ae16d55

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
cumprimento preferencial por meio eletrônico
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
1. INTIMAÇÃO a participar da $audienciaTipo designada nos termos do art. 53 da Lei nº 9.099/1995
Data e Hora: $audienciaDataHora
Modalidade: $audienciaModalidade
2. ADVERTÊNCIA de que:
2.1. Nesta audiência, haverá a oportunidade de oferecer resposta à execução por meio de embargos, a respeito de alguma irregularidade na execução (art. 53, § 1º, Lei nº 9.099/1995);
2.2. O não comparecimento à audiência ocasionará a continuação da execução.
EM CASO DE AUDIÊNCIA NA MODALIDADE VIRTUAL, DEVE PROCEDER À:
4. INDAGAÇÃO à parte se possui estrutura técnica (celular ou computador com internet) para a participação, conforme instruções ao final deste documento.
PODERÁ PARTICIPAR DA AUDIÊNCIA VIRTUAL DE FORMA TELEPRESENCIAL: (    ) SIM (    ) NÃO
IMPORTANTE:
a) Sendo inviável tecnicamente a participação em audiência telepresencial, deve comparecer presencialmente ao endereço informado no início deste documento, na data e hora marcadas, com antecedência mínima de 30 (trinta) minutos, levando um documento de identificação com foto;
b) Se não puder participar da audiência marcada, entre em contato antecipadamente com a Secretaria do Juizado e solicite a remarcação.
4. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
INSTRUÇÕES PARA PARTICIPAÇÃO DE AUDIÊNCIA NA MODALIDADE VIRTUAL:
[cel] Acesso à sala de Audiência Virtual:
[cel] A audiência virtual será realizada em sala virtual por meio da internet pela plataforma Microsoft Teams. / a) pelo endereço eletrônico https://projudi.tjpr.jus.br/projudi/, opção "Consulta por Chave de Validação", inserindo a "Chave da audiência/identificadora" $audienciaChave / b) por meio de link $audienciaLink / c) por meio de QR Code informado, apontando a câmera do celular para a figura abaixo: / $audienciaQRCode
[cel] Formas de acesso:
[cel] a) celular smartphone: instalar o aplicativo Microsoft Teams (não há necessidade de criação de conta); / b) computador em navegador da internet. / Para mais informações, acesse os vídeos instrutivos nos links https://youtu.be/WnqoRcZ_jHg e https://youtu.be/H9FhN10uuRw
[cel] Orientações para a realização de Audiência Virtual: / Para mais informações, acesse o vídeo apontando a câmera do celular para a figura abaixo: / $qrCodeAudienciaConciliacaoJEC
[cel] 1) Encontre um local silencioso para participar da audiência; / 2) Esteja com um documento oficial de identificação com foto em mãos (RG, CNH, Passaporte, Carteira de Trabalho), o qual deverá ser apresentado durante a audiência; / 3) Verifique se o celular smartphone ou computador utilizado possui conexão estável à internet e condições adequadas de tráfego de dados para garantia da qualidade de som e imagem; / 4) Verifique se o dispositivo é equipado com câmera e microfone em devido funcionamento; / 5) Entre no link de acesso com antecedência mínima de 15 (quinze) minutos; / 6) Caso necessite que seja apresentado algum documento do processo durante a audiência, solicite ao(à) condutor(a) da audiência seu compartilhamento na tela; / 7) Em caso de depoimento ou interrogatório, a pessoa questionada deverá estar sozinha no ambiente, exceto quando se tratar de menor de idade, o qual deverá estar acompanhado do representante legal.
```

---

## 07.215.002 MANDADO - INTIMAÇÃO - Execução de Título Extrajudicial - Bloqueio SISBAJUD - Audiência Pós Penhora - EXECUTADO

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.215.002+MANDADO+-+INTIMA%C3%87%C3%83O+-+Execu%C3%A7%C3%A3o+de+T%C3%ADtulo+Extrajudicial+-+Bloqueio+SISBAJUD+-+Audi%C3%AAncia+P%C3%B3s+Penhora+-+EXECUTADO.docx/d2d4483d-8200-20a5-8d74-fdde9b338476

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
cumprimento preferencial por meio eletrônico
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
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
a) Sendo inviável tecnicamente a participação em audiência telepresencial, deve comparecer presencialmente ao endereço informado no início deste documento, na data e hora marcadas, com antecedência mínima de 30 (trinta) minutos, levando um documento de identificação com foto;
b) Se não puder participar da audiência marcada, entre em contato antecipadamente com a Secretaria do Juizado e solicite a remarcação.
5. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
INSTRUÇÕES PARA PARTICIPAÇÃO DE AUDIÊNCIA NA MODALIDADE VIRTUAL:
[cel] Acesso à sala de Audiência Virtual:
[cel] A audiência virtual será realizada em sala virtual por meio da internet pela plataforma Microsoft Teams. / a) pelo endereço eletrônico https://projudi.tjpr.jus.br/projudi/, opção "Consulta por Chave de Validação", inserindo a "Chave da audiência/identificadora" $audienciaChave / b) por meio de link $audienciaLink / c) por meio de QR Code informado, apontando a câmera do celular para a figura abaixo: / $audienciaQRCode
[cel] Formas de acesso:
[cel] a) celular smartphone: instalar o aplicativo Microsoft Teams (não há necessidade de criação de conta); / b) computador em navegador da internet. / Para mais informações, acesse os vídeos instrutivos nos links https://youtu.be/WnqoRcZ_jHg e https://youtu.be/H9FhN10uuRw
[cel] Orientações para a realização de Audiência Virtual: / Para mais informações, acesse o vídeo apontando a câmera do celular para a figura abaixo: / $qrCodeAudienciaConciliacaoJEC
[cel] 1) Encontre um local silencioso para participar da audiência; / 2) Esteja com um documento oficial de identificação com foto em mãos (RG, CNH, Passaporte, Carteira de Trabalho), o qual deverá ser apresentado durante a audiência; / 3) Verifique se o celular smartphone ou computador utilizado possui conexão estável à internet e condições adequadas de tráfego de dados para garantia da qualidade de som e imagem; / 4) Verifique se o dispositivo é equipado com câmera e microfone em devido funcionamento; / 5) Entre no link de acesso com antecedência mínima de 15 (quinze) minutos; / 6) Caso necessite que seja apresentado algum documento do processo durante a audiência, solicite ao(à) condutor(a) da audiência seu compartilhamento na tela; / 7) Em caso de depoimento ou interrogatório, a pessoa questionada deverá estar sozinha no ambiente, exceto quando se tratar de menor de idade, o qual deverá estar acompanhado do representante legal.
```

---

## 07.216 MANDADO - INTIMAÇÃO - Regularizar Representação - RECLAMANTE

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.216+MANDADO+-+INTIMA%C3%87%C3%83O+-+Regularizar+Representa%C3%A7%C3%A3o+-+RECLAMANTE.docx/b2a697a6-9042-cea5-6438-013c02cdc07c

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
cumprimento preferencial por meio eletrônico
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
1. INTIMAÇÃO para:
1.1. Procurar um(a) novo(a) advogado(a) ou solicitar defensor(a) dativo(a), tendo em vista que houve a revogação/renúncia (desistência) do(a) anterior;
1.2. Cumprir o determinado no item 1.1 no prazo de 15 (quinze) dias úteis, a contar da data do recebimento desta intimação (Enunciado 13, Fonaje).
2. ADVERTÊNCIA de que:
2.1. Caso o valor da causa seja de até 20 (vinte) salários mínimos, o processo seguirá sem advogado(a), se novo(a) não for constituído(a);
2.2. Caso o valor da causa seja superior a 20 (vinte) salários mínimos - hipótese em que a presença de advogado(a) é obrigatória -, o processo será extinto se não houver o cumprimento da intimação no prazo (art. 76, § 1º, inc. I, CPC).
3. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.217 MANDADO - INTIMAÇÃO - Regularizar Representação - RECLAMADO

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.217+MANDADO+-+INTIMA%C3%87%C3%83O+-+Regularizar+Representa%C3%A7%C3%A3o+-+RECLAMADO.docx/26d9d59f-2e1b-739f-cff2-2f210b48fe90

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
cumprimento preferencial por meio eletrônico
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
1. INTIMAÇÃO para:
1.1. Procurar um(a) novo(a) advogado(a) ou solicitar defensor(a) dativo(a), tendo em vista que houve a revogação/renúncia (desistência) do(a) anterior;
1.2. Cumprir o determinado no item 1.1 no prazo de 15 (quinze) dias úteis, a contar da data do recebimento desta intimação (Enunciado 13, Fonaje).
2. ADVERTÊNCIA de que:
2.1. Caso o valor da causa seja de até 20 (vinte) salários mínimos, o processo seguirá sem advogado(a), se novo(a) não for constituído(a);
2.2. Caso o valor da causa seja superior a 20 (vinte) salários mínimos - hipótese em que a presença de advogado(a) é obrigatória -, o(a) reclamado(a) poderá ser considerado(a) revel, ou seja, que deixou de comparecer no processo para se defender, se não houver o cumprimento da intimação no prazo (art. 76, § 1º, inc. II, CPC; art. 20, Lei nº 9.099/1995).
3. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.218 MANDADO - INTIMAÇÃO - Prosseguimento - RECLAMANTE

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.218+MANDADO+-+INTIMA%C3%87%C3%83O+-+Prosseguimento+-+RECLAMANTE.docx/34127a38-0299-d09e-eef2-36425ba34839

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
cumprimento preferencial por meio eletrônico
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
1. INTIMAÇÃO para:
1.1. Dar prosseguimento ao processo, se ainda for do seu interesse;
1.2. Cumprir o determinado no item 1.1 no prazo de 5 (cinco) dias úteis, a contar da data do recebimento desta intimação (Enunciado 13, Fonaje).
2. ADVERTÊNCIA de que, se não houver manifestação no prazo, o processo poderá será extinto (art. 485, § 1º, CPC).
3. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.219 MANDADO - INTIMAÇÃO - Leilão

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.219+MANDADO+-+INTIMA%C3%87%C3%83O+-+Leil%C3%A3o+-+EXEQUENTE.docx/852199d2-a09a-2e77-3859-f01c33a1cb1c

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
cumprimento preferencial por meio eletrônico
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
1. INTIMAÇÃO sobre o leilão (tentativa de venda) do(s) bem(ns) penhorado(s) no processo, que foi marcado para as seguintes datas:
1º Leilão: dia XX/XX/XXXX, às xx:xx
2º Leilão: dia XX/XX/XXXX, às xx:xx
Segue manifestação do leiloeiro em anexo.
2. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.220 MANDADO - INTIMAÇÃO - Genérica

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.220+MANDADO+-+INTIMA%C3%87%C3%83O+-+Gen%C3%A9rica.docx/26f0050c-90f8-0abd-1a51-1f87fc1f9fdf

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
cumprimento preferencial por meio eletrônico
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
1. INTIMAÇÃO para:
1.1. xxxxx
2. ADVERTÊNCIA de que:
2.1. xxxxx
3. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.221 MANDADO - PENHORA, AVALIAÇÃO e INTIMAÇÃO - Cumprimento de Sentença - Veículo RENAJUD

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.221+MANDADO+-+PENHORA%2C+AVALIA%C3%87%C3%83O+e+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+RENAJUD.docx/b4bdefdb-a235-6a27-a01d-b3d1fdbc150d

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
1. PENHORA sobre o(s) veículo(s) restrito(s) ao sistema Renajud e descrito(s) abaixo e/ou de tantos bens do(a) executado(a) quanto bastem para o pagamento do valor atualizado do débito (art. 831, CPC), conforme cálculo anexo, inclusive daqueles que integram sua residência ou o estabelecimento, quando esta for pessoa jurídica, (art. 836, § 1º, CPC), desde que não essenciais à habitabilidade (Enunciado 14, Fonaje) e passíveis de constrição judicial, lavrando-se o respectivo Auto de Penhora. Atente-se o(a) Sr(a). Oficial(a) para os bens eventualmente indicados pela parte exequente e à ordem de preferência prevista nos arts. 833, inc. II, e 835 do Código de Processo Civil.
Dados do veículo
Renavam: [inserir]
Marca/Modelo: [inserir]
Placa: [inserir]
Ano fabricação/modelo: [inserir]
Cor: [inserir]
2. ADVERTÊNCIA à parte executada de que:
2.1. Pode indicar bens para serem penhorados (arts. 513 e 771 c/c art. 829, § 2º, CPC);
2.2. Considera-se conduta atentatória à dignidade da justiça dificultar ou embaraçar a realização da penhora (art. 774, CPC), sujeito à aplicação de multa de até 20% (vinte por cento) do valor atualizado do débito.
Feita a penhora, deverá proceder à:
3. INTIMAÇÃO do ato de penhora e de que poderá apresentar impugnação à penhora, no prazo de 15 (quinze) dias úteis, contados de sua intimação (art. 525, § 11, CPC).
4. AVALIAÇÃO dos bens penhorados e lavratura de laudo de vistoria, com a descrição de suas características e o estado em que se encontram, anexando-o ao Auto de Penhora (art. 872, CPC). Caso não possa proceder à avaliação por depender de conhecimentos especializados, deverá comunicar o Juízo para que seja nomeado avaliador (art. 870, parágrafo único, CPC).
5. CIENTIFICAÇÃO de que o(a) executado(a) fica como depositário(a) dos bens penhorados (arts. 838, inc. IV, e 840, CPC) e da responsabilidade cabível ao depositário infiel (art. 161, parágrafo único, CPC).
Não encontrando quaisquer bens penhoráveis, deverá descrever na certidão os que integram a residência ou o estabelecimento do(a) devedor(a) (art. 836, § 1º, CPC), bem como se existe outra pessoa instalada no local e possíveis informações a respeito.
6. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.222 MANDADO - PENHORA e AVALIAÇÃO - Execução de Título Extrajudicial - Veículo RENAJUD

Arquivo: https://gesprijud.tjpr.jus.br/documents/d/gesprijud/07-222-mandado-penhora-e-avaliacao-execucao-de-titulo-extrajudicial-veiculo-renajud

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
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
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.223.001 MANDADO - PENHORA, AVALIAÇÃO e INTIMAÇÃO - Cumprimento de Sentença - Bens genéricos

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.223.001+MANDADO+-+PENHORA%2C+AVALIA%C3%87%C3%83O+e+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+Bens+gen%C3%A9ricos/ac3fc3d6-8318-293b-58ff-f90d932d6afd

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
1. PENHORA sobre tantos bens do(a) executado(a) quanto bastem para o pagamento do valor atualizado do débito (art. 831, CPC), conforme cálculo anexo, inclusive daqueles que guarnecem a residência da parte executada ou o estabelecimento, quando esta for pessoa jurídica, (art. 836, § 1º, CPC), desde que não essenciais à habitabilidade (Enunciado 14, Fonaje) e passíveis de constrição judicial, lavrando-se o respectivo Auto de Penhora. Atente-se o(a) Sr(a). Oficial(a) para os bens eventualmente indicados pela parte exequente e à ordem de preferência prevista nos arts. 833, inc. II, e 835 do Código de Processo Civil.
2. ADVERTÊNCIA à parte executada de que:
2.1. Poderá indicar bens para serem penhorados (arts. 513 e 771 c/c art. 829, § 2º, CPC);
2.2. Considera-se conduta atentatória à dignidade da justiça dificultar ou embaraçar a realização da penhora (art. 774, CPC), sujeito à aplicação de multa de até 20% (vinte por cento) do valor atualizado do débito.
Feita a penhora, deverá proceder à:
3. INTIMAÇÃO do ato de penhora e de que poderá apresentar impugnação à penhora, no prazo de 15 (quinze) dias úteis, contados de sua intimação (art. 525, § 11, CPC).
4. AVALIAÇÃO dos bens penhorados e lavratura de laudo de vistoria, com a descrição de suas características e o estado em que se encontram, anexando-o ao Auto de Penhora (art. 872, CPC). Caso não possa proceder à avaliação por depender de conhecimentos especializados, deverá comunicar o Juízo para que seja nomeado avaliador (art. 870, parágrafo único, CPC).
5. CIENTIFICAÇÃO de que o(a) executado(a) fica como depositário(a) dos bens penhorados (arts. 838, inc. IV, e 840, CPC) e da responsabilidade cabível ao depositário infiel (art. 161, parágrafo único, CPC).
Não encontrando quaisquer bens penhoráveis, deverá descrever na certidão os que guarnecem a residência ou o estabelecimento do devedor (art. 836, § 1º, CPC), bem como se existe outra pessoa instalada no local e possíveis informações a respeito.
6. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.223.002 MANDADO - PENHORA, AVALIAÇÃO e INTIMAÇÃO - Cumprimento de Sentença - Bem Imóvel

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.223.002+MANDADO+-+PENHORA%2C+AVALIA%C3%87%C3%83O+e+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+Bem+Im%C3%B3vel.docx/452b864c-f49f-b038-3b93-0e2ba6821589

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
1. PENHORA do imóvel de matrícula nº XXXXXX, registrado no Xº Serviço de Registro de Imóveis da Comarca de XXXXXXX, e de propriedade de $parteSelecionadaDadosBasicos, lavrando-se o respectivo Auto de Penhora.
2. ADVERTÊNCIA à parte executada de que considera-se conduta atentatória à dignidade da justiça dificultar ou embaraçar a realização da penhora (art. 774, CPC), sujeito à aplicação de multa de até 20% (vinte por cento) do valor atualizado do débito.
Feita a penhora, deverá proceder à:
3. INTIMAÇÃO do ato de penhora e de que poderá apresentar impugnação à penhora, no prazo de 15 (quinze) dias úteis, contados de sua intimação (art. 525, § 11, CPC).
3.1. Recaindo a penhora sobre bem imóvel ou direito real sobre imóvel, e sendo o(a) executado(a) casado(a), o Sr(a). Oficial(a) deverá também INTIMAR o(a) CÔNJUGE deste(a), exceto se forem casados em regime de separação absoluta de bens (art. 842, CPC).
4. AVALIAÇÃO dos bens penhorados e lavratura de laudo de vistoria, com a descrição de suas características e o estado em que se encontram, anexando-o ao Auto de Penhora (art. 872, CPC). Caso não possa proceder à avaliação por depender de conhecimentos especializados, deverá comunicar o Juízo para que seja nomeado avaliador (art. 870, parágrafo único, CPC).
5. CIENTIFICAÇÃO de que o(a) executado(a) fica como depositário(a) do(s) bem(ns) penhorado(s) (arts. 838, inc. IV, e 840, CPC) e da responsabilidade cabível ao depositário infiel (art. 161, parágrafo único, CPC).
Não encontrando quaisquer bens penhoráveis, deverá descrever na certidão os que guarnecem a residência ou o estabelecimento do devedor (art. 836, § 1º, CPC), bem como se existe outra pessoa instalada no local e possíveis informações a respeito.
6. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.224.001 MANDADO - PENHORA e AVALIAÇÃO - Execução de Título Extrajudicial - Bens genéricos

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.224.001+MANDADO+-+PENHORA+e+AVALIA%C3%87%C3%83O+-+Execu%C3%A7%C3%A3o+de+T%C3%ADtulo+Extrajudicial+-+Bens+gen%C3%A9ricos/43c2a16d-2ff9-6450-7796-7ea44339cbdd

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
1. PENHORA sobre tantos bens do(a) executado(a) quanto bastem para o pagamento do valor atualizado do débito (art. 831, CPC), conforme cálculo anexo, inclusive daqueles que guarnecem a residência da parte executada ou o estabelecimento, quando esta for pessoa jurídica, (art. 836, § 1º, CPC), desde que não essenciais à habitabilidade (Enunciado 14, Fonaje) e passíveis de constrição judicial, lavrando-se o respectivo Auto de Penhora. Atente-se o(a) Sr(a). Oficial(a) para os bens eventualmente indicados pela parte exequente e à ordem de preferência prevista nos arts. 833, inc. II, e 835 do Código de Processo Civil.
2. ADVERTÊNCIA à parte executada de que:
2.1. Poderá indicar bens para serem penhorados (arts. 513 e 771 c/c art. 829, § 2º, CPC);
2.2. Realizada a penhora de bens, será chamado(a) para comparecer a uma audiência de conciliação, quando poderá oferecer resposta à execução por meio de embargos (art. 53, Lei nº 9.099/1995);
2.3. Independentemente de penhora, poderá solicitar a realização de uma audiência de conciliação em qualquer fase do processo;
2.4. Considera-se conduta atentatória à dignidade da justiça dificultar ou embaraçar a realização da penhora (art. 774, CPC), sujeito à aplicação de multa de até 20% (vinte por cento) do valor atualizado do débito.
Feita a penhora, deverá proceder à:
3. AVALIAÇÃO dos bens penhorados e lavratura de laudo de vistoria, com a descrição de suas características e o estado em que se encontram, anexando-o ao Auto de Penhora (art. 872, CPC). Caso não possa proceder à avaliação por depender de conhecimentos especializados, deverá comunicar o Juízo para que seja nomeado avaliador (art. 870, parágrafo único, CPC).
4. CIENTIFICAÇÃO de que o(a) executado(a) fica como depositário(a) dos bens penhorados (arts. 838, inc. IV, e 840, CPC) e da responsabilidade cabível ao depositário infiel (art. 161, parágrafo único, CPC).
Não encontrando quaisquer bens penhoráveis, deverá descrever na certidão os que guarnecem a residência ou o estabelecimento do devedor (art. 836, § 1º, CPC), bem como se existe outra pessoa instalada no local e possíveis informações a respeito.
5. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.224.002 MANDADO - PENHORA e AVALIAÇÃO - Execução de Título Extrajudicial - Bem Imóvel

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.224.002+MANDADO+-+PENHORA+e+AVALIA%C3%87%C3%83O+-+Execu%C3%A7%C3%A3o+de+T%C3%ADtulo+Extrajudicial+-+Bem+Im%C3%B3vel.docx/787d481c-4c7d-c38a-40bd-2b97f0a2bd00

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
1. PENHORA do imóvel de matrícula nº XXXXXX, registrado no Xº Serviço de Registro de Imóveis da Comarca de XXXXXXX, e de propriedade de $parteSelecionadaDadosBasicos, lavrando-se o respectivo Auto de Penhora.
2. ADVERTÊNCIA à parte executada de que:
2.1. Realizada a penhora de bens, será chamado(a) para comparecer a uma audiência de conciliação, quando poderá oferecer resposta à execução por meio de embargos (art. 53, Lei nº 9.099/1995);
2.2. Independentemente de penhora, poderá solicitar a realização de uma audiência de conciliação em qualquer fase do processo;
2.3. Considera-se conduta atentatória à dignidade da justiça dificultar ou embaraçar a realização da penhora (art. 774, CPC), sujeito à aplicação de multa de até 20% (vinte por cento) do valor atualizado do débito.
Feita a penhora, deverá proceder à:
3. AVALIAÇÃO dos bens penhorados e lavratura de laudo de vistoria, com a descrição de suas características e o estado em que se encontram, anexando-o ao Auto de Penhora (art. 872, CPC). Caso não possa proceder à avaliação por depender de conhecimentos especializados, deverá comunicar o Juízo para que seja nomeado avaliador (art. 870, parágrafo único, CPC).
4. CIENTIFICAÇÃO de que o(a) executado(a) fica como depositário(a) do(s) bem(ns) penhorado(s) (arts. 838, inc. IV, e 840, CPC) e da responsabilidade cabível ao depositário infiel (art. 161, parágrafo único, CPC).
Não encontrando quaisquer bens penhoráveis, deverá descrever na certidão os que guarnecem a residência ou o estabelecimento do devedor (art. 836, § 2º, CPC), bem como se existe outra pessoa instalada no local e possíveis informações a respeito.
5. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.225 MANDADO - INTIMAÇÃO - Cumprimento de Sentença - Bloqueio SISBAJUD

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.225+MANDADO+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+Bloqueio+SISBAJUD.docx/4f118c17-a75d-fd4d-6b95-d22f28227997

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
cumprimento preferencial por meio eletrônico
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
1. INTIMAÇÃO de que:
1.1. Houve o bloqueio de valores realizado em sua conta bancária, conforme decisão anexa;
1.2. Há a possibilidade de se manifestar sobre a impenhorabilidade, irregularidade ou excesso de valores bloqueados (art. 854, §§ 2º e 3º, CPC), no prazo de 5 (cinco) dias úteis, a contar da data do recebimento desta intimação (Enunciado 13, Fonaje);
1.3. Não apresentada a manifestação - ou, caso apresentada, seja rejeitada pelo(a) Juiz(a) -, a indisponibilidade será convertida em penhora sem necessidade de lavratura de termo de penhora, sendo os valores bloqueados transferidos para uma conta judicial (Enunciado 140, Fonaje);
1.4. Convertida a indisponibilidade em penhora, poderá apresentar impugnação à penhora, no prazo de 15 (quinze) dias úteis, contados de sua intimação (art. 525, § 11, CPC).
2. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995), inclusive para fins de intimação de penhora (art. 841, § 4º, CPC).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.226 MANDADO - INTIMAÇÃO - Cumprimento de Sentença - Penhora no Rosto dos Autos

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.226+MANDADO+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+Penhora+no+Rosto+dos+Autos.docx/5ea92925-c6b4-2b5b-00f4-c284c2e89678

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
cumprimento preferencial por meio eletrônico
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
1. INTIMAÇÃO de que:
1.1. Houve a penhora, conforme decisão e Termo de Penhora anexos, realizada NO ROSTO DOS AUTOS de nº XXXXXXX-XX.XXXX.X.XX.XXXX, em trâmite na XXª Vara de XXX da Comarca de Xxxxx, no valor de R$ XXX,XX (xxxx reais e xxxxxxxx centavos) sobre crédito a ser recebido naquele processo (art. 860, CPC);
1.2. Poderá apresentar impugnação à penhora, no prazo de 15 (quinze) dias úteis, contados de sua intimação (art. 525, § 11, CPC).
2. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.227 MANDADO - INTIMAÇÃO e AVALIAÇÃO - Cumprimento de Sentença - Penhora de Bem Imóvel por termo

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.227+MANDADO+-+INTIMA%C3%87%C3%83O+e+AVALIA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+Penhora+de+Bem+Im%C3%B3vel+por+termo.docx/7300009b-a2cc-b1d2-0fea-23c3b2f69f4c

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
1. INTIMAÇÃO de que:
1.1. Houve a penhora, conforme decisão e Termo de Penhora anexos, do imóvel de matrícula nº XXXXXX, registrado no Xº Serviço de Registro de Imóveis da Comarca de XXXXXXX, e de propriedade de $parteSelecionadaDadosBasicos.
1.2. Recaindo a penhora sobre bem imóvel ou direito real sobre imóvel, e sendo o(a) executado(a) casado(a), o Sr(a). Oficial(a) deverá também INTIMAR o(a) CÔNJUGE deste(a), exceto se forem casados em regime de separação absoluta de bens (art. 842, CPC).
1.3. Poderá apresentar impugnação à penhora, no prazo de 15 (quinze) dias úteis, contados de sua intimação (art. 525, § 11, CPC).
2. CIENTIFICAÇÃO de que o(a) executado(a) fica como depositário(a) do(s) bem(ns) penhorado(s) (arts. 838, inc. IV, e 840, CPC) e da responsabilidade cabível ao depositário infiel (art. 161, parágrafo único, CPC).
3. AVALIAÇÃO dos bem(ns) penhorado(s) e lavratura de laudo de vistoria, com a descrição de suas características e o estado em que se encontram (art. 872, CPC). Caso não possa proceder à avaliação por depender de conhecimentos especializados, deverá comunicar o Juízo para que seja nomeado avaliador (art. 870, parágrafo único, CPC).
4. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.228 MANDADO - INTIMAÇÃO, AVALIAÇÃO e DEPÓSITO - Cumprimento de Sentença - Penhora de Veículo por termo

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.228+MANDADO+-+INTIMA%C3%87%C3%83O%2C+AVALIA%C3%87%C3%83O+e+DEP%C3%93SITO+-+Cumprimento+de+Senten%C3%A7a+-+Penhora+de+Ve%C3%ADculo+por+termo.docx/e9fd0918-5c9a-59e3-c3b8-084ef7fb25f2

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
1. INTIMAÇÃO:
1.1. Da penhora realizada sobre o(s) veículo(s) restrito(s) ao sistema Renajud e descrito abaixo, conforme Termo de Penhora em anexo (art. 845, § 1º, CPC), vez que não houve pagamento voluntário do valor da condenação (art. 52, Lei nº 9.099/1995 c/c art. 525, CPC);
1.2. De que poderá apresentar impugnação à penhora, no prazo de 15 (quinze) dias úteis, contados de sua intimação (art. 525, § 11, CPC).
Dados do veículo
Renavam: [inserir]
Marca/Modelo: [inserir]
Placa: [inserir]
Ano fabricação/modelo: [inserir]
Cor: [inserir]
2. AVALIAÇÃO dos bens penhorados e lavratura de laudo de vistoria, com a descrição de suas características e o estado em que se encontram (art. 872, CPC). Caso não possa proceder à avaliação por depender de conhecimentos especializados, deverá comunicar o Juízo para que seja nomeado avaliador (art. 870, parágrafo único, CPC).
3. CIENTIFICAÇÃO de que o(a) executado(a) fica como depositário(a) do(s) bem(ns) penhorado(s) (arts. 838, inc. IV, e 840, CPC) e da responsabilidade cabível ao depositário infiel (art. 161, parágrafo único, CPC).
4. ADVERTÊNCIA à parte executada de que considera-se conduta atentatória à dignidade da justiça resistir injustificadamente às ordens judiciais (art. 774, CPC), sujeito à aplicação de multa de até 20% (vinte por cento) do valor atualizado do débito.
5. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995), inclusive para fins de intimação de penhora (art. 841, § 4º, CPC).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.229 MANDADO - REMOÇÃO, AVALIAÇÃO e DEPÓSITO - Veículo Penhorado

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.229+MANDADO+-+REMO%C3%87%C3%83O%2C+AVALIA%C3%87%C3%83O+e+DEP%C3%93SITO+-+Ve%C3%ADculo+Penhorado.docx/9ab3831f-7cd5-6c0a-33e6-750dcc75f3cf

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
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
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.230 MANDADO - INTIMAÇÃO - Impugnação à Contestação

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.230+MANDADO+-+INTIMA%C3%87%C3%83O+-+Impugna%C3%A7%C3%A3o+%C3%A0+Contesta%C3%A7%C3%A3o.docx/3ef90482-dc14-0e53-aa04-3a7b1ad696b0

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
cumprimento preferencial por meio eletrônico
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
1. INTIMAÇÃO para:
1.1. Apresentar impugnação à contestação (isto é, manifestar-se sobre a defesa apresentada pela parte ré), se houver interesse;
1.2. Cumprir o determinado no item 1.1 no prazo de 15 (quinze) dias úteis, a contar da data do recebimento desta intimação (Enunciado 13, Fonaje).
2. ADVERTÊNCIA de que o processo seguirá normalmente, caso não haja manifestação.
3. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.231 MANDADO - CONDUÇÃO - Audiência de Instrução e Julgamento - TESTEMUNHA

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.231+MANDADO+-+CONDU%C3%87%C3%83O+-+Audi%C3%AAncia+de+Instru%C3%A7%C3%A3o+e+Julgamento+-+TESTEMUNHA.docx/380a9cb8-9578-e589-73e7-7952d650dd9d

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
1. CONDUÇÃO COERCITIVA para participar da $audienciaTipo designada
Data e Hora: $audienciaDataHora
Modalidade: $audienciaModalidade
2. ADVERTÊNCIA de que o(a) Juiz(a) poderá aplicar multa à testemunha faltosa, sem prejuízo de processo penal por crime de desobediência, e condená-la ao pagamento das custas da diligência do(a) Oficial(a) de Justiça.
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

## 07.232 MANDADO - INTIMAÇÃO - Sentença de Extinção - Condenação em Custas (art. 51) - RECLAMANTE

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.232+MANDADO+-+INTIMA%C3%87%C3%83O+-+Senten%C3%A7a+de+Extin%C3%A7%C3%A3o+-+Condena%C3%A7%C3%A3o+em+Custas+%28art.+51%29+-+RECLAMANTE.docx/c94e5b78-b1f2-db6c-2553-fcbaad4b4859

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
cumprimento preferencial por meio eletrônico
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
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
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.233 MANDADO - INTIMAÇÃO - Sentença de Homologação

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.233+MANDADO+-+INTIMA%C3%87%C3%83O+-+Senten%C3%A7a+de+Homologa%C3%A7%C3%A3o.docx/5b482c79-6c18-3f5b-e77e-247fe8030afa

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
cumprimento preferencial por meio eletrônico
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
1. INTIMAÇÃO sobre o conteúdo da sentença de homologação do acordo (em anexo) aceito pelo(a) Juiz(a) no processo acima indicado.
2. ADVERTÊNCIA de que:
2.1. O processo será arquivado;
2.2. Em caso de não cumprimento do acordo, poderá ser solicitado seu desarquivamento e o cumprimento judicial pelo credor, sendo intimado o devedor executado para pagar o débito.
3. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.234 MANDADO - INTIMAÇÃO - Contrarrazões - Recurso Inominado

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.234+MANDADO+-+INTIMA%C3%87%C3%83O+-+Contrarraz%C3%B5es+-+Recurso+Inominado.docx/3a542412-f4d0-b448-61ad-711d355663ec

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
cumprimento preferencial por meio eletrônico
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
1. INTIMAÇÃO de que houve apresentação de recurso contra a sentença, pela parte contrária.
1.1. Se houver interesse, poderá apresentar resposta ao recurso (contrarrazões) interposto pela parte contrária;
1.2. Caso decida apresentar resposta ao recurso, deverá constituir advogado(a) (art. 41, § 2º, Lei nº 9.099/1995);
1.3. O prazo para cumprir o determinado no item 1.1 será de 10 (dez) dias úteis, a contar da data do recebimento desta intimação (Enunciado 13, Fonaje).
2. ADVERTÊNCIA de que, apresentada ou não a resposta ao recurso, o processo seguirá para análise da Turma Recursal.
3. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais.
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.235 MANDADO - CITAÇÃO e INTIMAÇÃO - Contrarrazões - Petição inicial indeferida

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894927/07.235+MANDADO+-+CITA%C3%87%C3%83O+e+INTIMA%C3%87%C3%83O+-+Contrarraz%C3%B5es+-+Peti%C3%A7%C3%A3o+inicial+indeferida.docx/9bea1487-c2fd-89c9-3c85-31aa1acd8254

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
cumprimento preferencial por meio eletrônico
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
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
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.236 MANDADO - CITAÇÃO e INTIMAÇÃO - Audiência UNA - RECLAMADO

*Marcação no quadro: Novo*

Arquivo: https://gesprijud.tjpr.jus.br/documents/d/gesprijud/07-236-mandado-citacao-e-intimacao-audiencia-una-reclamado

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Tipo do Mandado: $!mandado.getTipoMandadoOficialJustica().getDescricao()
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao() de $cumprimentoCartorio.getNaturezaMandado().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo: $cumprimentoCartorio.getDescrevePrazo()#end
cumprimento preferencial por meio eletrônico
O(A) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à:
1. CITAÇÃO sobre o PEDIDO INICIAL do processo.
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
a) Sendo inviável tecnicamente a participação em audiência telepresencial, deve comparecer presencialmente ao endereço informado no início deste documento, na data e hora marcadas, com antecedência mínima de 30 (trinta) minutos, levando um documento de identificação com foto;
b) Se não puder participar da audiência marcada, entre em contato antecipadamente com a Secretaria do Juizado e solicite a remarcação.
5. SOLICITAÇÃO de seus contatos eletrônicos, nos quais poderá receber comunicações processuais
TELEFONE CELULAR (____)_______________________________. COM WHATSAPP? (   ) SIM (   ) NÃO
E-MAIL _________________________________________________
O(A) Oficial(a) de Justiça também deverá questionar se o(a) destinatário(a) possui outros endereços onde pode ser localizado(a) ou meios para ser contatado(a), assim como deverá certificar detalhadamente as informações colhidas ou esclarecer a impossibilidade de obtê-las.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
INSTRUÇÕES PARA PARTICIPAÇÃO DE AUDIÊNCIA NA MODALIDADE VIRTUAL:
[cel] Acesso à sala de Audiência Virtual:
[cel] A audiência virtual será realizada em sala virtual por meio da internet pela plataforma Microsoft Teams. / a) pelo endereço eletrônico https://projudi.tjpr.jus.br/projudi/, opção "Consulta por Chave de Validação", inserindo a "Chave da audiência/identificadora" $audienciaChave / b) por meio de link $audienciaLink / c) por meio de QR Code informado, apontando a câmera do celular para a figura abaixo: / $audienciaQRCode
[cel] Formas de acesso:
[cel] a) celular smartphone: instalar o aplicativo Microsoft Teams (não há necessidade de criação de conta); / b) computador em navegador da internet. / Para mais informações, acesse os vídeos instrutivos nos links https://youtu.be/WnqoRcZ_jHg e https://youtu.be/H9FhN10uuRw
[cel] Orientações para a realização de Audiência Virtual: / Para mais informações, acesse o vídeo apontando a câmera do celular para a figura abaixo: / $qrCodeAudienciaConciliacaoJEC
[cel] 1) Encontre um local silencioso para participar da audiência; / 2) Esteja com um documento oficial de identificação com foto em mãos (RG, CNH, Passaporte, Carteira de Trabalho), o qual deverá ser apresentado durante a audiência; / 3) Verifique se o celular smartphone ou computador utilizado possui conexão estável à internet e condições adequadas de tráfego de dados para garantia da qualidade de som e imagem; / 4) Verifique se o dispositivo é equipado com câmera e microfone em devido funcionamento; / 5) Entre no link de acesso com antecedência mínima de 15 (quinze) minutos; / 6) Caso necessite que seja apresentado algum documento do processo durante a audiência, solicite ao(à) condutor(a) da audiência seu compartilhamento na tela; / 7) Em caso de depoimento ou interrogatório, a pessoa questionada deverá estar sozinha no ambiente, exceto quando se tratar de menor de idade, o qual deverá estar acompanhado do representante legal.
```
