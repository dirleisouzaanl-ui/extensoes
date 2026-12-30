# 07. Mandado — modelos GESPRIJUD (Juizado Especial da Fazenda Pública)

- Tipo de cumprimento (PROJUDI): Mandado
- Tipo de documento: Mandado
- Fonte: https://gesprijud.tjpr.jus.br/quadros-de-modelos-projudi-juizados (coleta em 30/12/2026)
- Texto extraído dos arquivos .docx de consulta. `[cel]` marca conteúdo de célula de tabela; ` / ` separa parágrafos dentro da célula.
- A expedição real deve usar o modelo de mesmo nome no PROJUDI, que pode estar mais atualizado.

---

## TEMPLATE - MANDADO - JEFP

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69897651/TEMPLATE+-+MANDADO.docx/e4bf5cb7-f719-11c1-f501-ff3dca95f123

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
MANDA ao(à) Sr(a). Oficial(a) de Justiça que proceda à XXX
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.270.001 MANDADO - CITAÇÃO e INTIMAÇÃO - Audiência - RECLAMADO - EMPRESA PÚBLICA

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69897651/07.270+MANDADO+-+CITA%C3%87%C3%83O+e+INTIMA%C3%87%C3%83O+-+Liminar+-+RECLAMADO.docx/cee5a33f-afc4-040e-8de8-d9bd1b07f143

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
1. CITAÇÃO, na pessoa do seu representante judicial (art. 6º, Lei nº 12.153/2009 c/c arts. 242, § 3º, e 246, § 1º, CPC), para comparecer à audiência conciliatória.
$audienciaTipo designada
Data e Hora: $audienciaDataHora
Modalidade: $audienciaModalidade
2. INTIMAÇÃO a fornecer ao juizado a documentação de que disponha para esclarecimento da causa, até a data da audiência de conciliação (art. 9º, Lei nº 12.153/2009).
3. ADVERTÊNCIA de que:
3.1. Os representantes judiciais das partes rés presentes à audiência poderão conciliar, transigir ou desistir nos processos da competência dos Juizados Especiais, nos termos e nas hipóteses previstas na lei do respectivo ente da Federação;
3.2. Caso deseje, poderá levar, no máximo, 3 (três) testemunhas à audiência de conciliação;
3.3. Durante a audiência de conciliação, o conciliador poderá ouvir as partes e testemunhas sobre os contornos fáticos da controvérsia, para fins de encaminhamento da composição amigável (art. 16, § 1º, Lei nº 12.153/2009);
3.4. Caso não tenha acordo na audiência de conciliação, a ação poderá ser julgada antecipadamente ou, se for o caso, ser marcada uma audiência de instrução e julgamento, onde serão ouvidas as testemunhas e apresentadas outras provas, podendo o Juiz dispensar novos depoimentos, se entender suficientes para o julgamento da causa os esclarecimentos já constantes e não houver impugnação das partes (art. 16, § 2º, Lei nº 12.153/2009);
3.5. Tratando-se de relação de consumo, adverte-se que poderá ser determinada a inversão do ônus da prova, conforme o art. 6º, inc. VIII, do Código de Defesa do Consumidor.
EM CASO DE AUDIÊNCIA NA MODALIDADE VIRTUAL, DEVE PROCEDER À:
4. INDAGAÇÃO à parte se possui estrutura técnica (celular ou computador com internet) para a participação, conforme instruções ao final deste documento.
PODERÁ PARTICIPAR DA AUDIÊNCIA VIRTUAL DE FORMA TELEPRESENCIAL: (    ) SIM (    ) NÃO
IMPORTANTE:
a) Sendo inviável tecnicamente a participação em audiência telepresencial, deve comparecer presencialmente ao endereço informado no início deste documento, na data e hora marcadas, com antecedência mínima de 30 (trinta) minutos, levando um documento de identificação com foto;
b) Se não puder participar da audiência marcada, entre em contato antecipadamente com a Secretaria do Juizado e solicite a remarcação.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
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

## 07.270.002 MANDADO - CITAÇÃO e INTIMAÇÃO - Contestação - Dispensa audiência - RECLAMADO - PJDP

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69897651/07.270.002+MANDADO+-+CITA%C3%87%C3%83O+e+INTIMA%C3%87%C3%83O+-+Contesta%C3%A7%C3%A3o+-+Dispensa+audi%C3%AAncia+-+RECLAMADO+-+PJDP.docx/6829916f-59e9-bec2-4a07-89aa1456c7e4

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
1. CITAÇÃO, na pessoa do seu representante judicial (art. 6º, Lei nº 12.153/2009 c/c arts. 242, § 3º, e 246, § 1º, CPC), sobre o PEDIDO INICIAL do processo.
2. INTIMAÇÃO para:
2.1. Apresentar resposta (contestação) ao pedido inicial, no prazo de 15 (quinze) / 30 (trinta) dias úteis, nos termos dos arts. 6º, 7º e 27 da Lei nº 12.153/2009 c/c art. 12-A da Lei n° 9.099/1995 e art. 335 do Código de Processo Civil, a contar da data do recebimento desta intimação (Enunciado 13, Fonaje Cível);
2.2. Fornecer ao Juizado a documentação de que disponha para esclarecimento da causa (art. 9º, Lei nº 12.153/2009).
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 07.270.003 MANDADO - INTIMAÇÃO - Audiência de Instrução e Julgamento - RECLAMADO

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69897651/07.270.003+MANDADO+-+INTIMA%C3%87%C3%83O+-+Audi%C3%AAncia+de+Instru%C3%A7%C3%A3o+e+Julgamento+-+RECLAMADO.docx/291c5205-8c89-8780-9c6f-1f2fd6d52146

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
1. INTIMAÇÃO a participar da $audienciaTipo designada
Data e Hora: $audienciaDataHora
Modalidade: $audienciaModalidade
EM CASO DE AUDIÊNCIA NA MODALIDADE VIRTUAL, DEVE PROCEDER À:
2. INDAGAÇÃO à parte se possui estrutura técnica (celular ou computador com internet) para a participação, conforme instruções ao final deste documento.
PODERÁ PARTICIPAR DA AUDIÊNCIA VIRTUAL DE FORMA TELEPRESENCIAL: (    ) SIM (    ) NÃO
IMPORTANTE:
a) Sendo inviável tecnicamente a participação em audiência telepresencial, deve comparecer presencialmente ao endereço informado no início deste documento, na data e hora marcadas, com antecedência mínima de 30 (trinta) minutos, levando um documento de identificação com foto;
b) Se não puder participar da audiência marcada, entre em contato antecipadamente com a Secretaria do Juizado e solicite a remarcação.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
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

## 07.271.001 MANDADO - INTIMAÇÃO - Sentença - AUTOR VENCEDOR

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69897651/07.271+MANDADO+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+EXEQUENTE.docx/2e755030-6d2f-5d27-37f7-a4d40d2fd26c

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial da Fazenda Pública de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. INTIMAÇÃO sobre:
1.1. O conteúdo da sentença (em anexo) dada pelo(a) Juiz(a) no processo acima indicado;
1.2. A possibilidade de recorrer, no prazo de 10 (dez) dias úteis, a contar da data de recebimento desta intimação (Enunciado 13, Fonaje Cível), por meio de advogado(a) e efetuando o pagamento das custas recursais, exceto nos casos de Gratuidade da Justiça (arts. 41 e 42, Lei nº 9.099/1995; Lei nº 18.413/2014).
2. INTIMAÇÃO de que o cumprimento da sentença apenas terá início após o trânsito em julgado da sentença (ou seja, quando não houver mais recurso pendente de julgamento e a sentença não puder mais ser alterada) e solicitação formal da parte autora vencedora.
2.1. Após o trânsito em julgado da sentença, o processo aguardará a manifestação sobre o interesse no início de sua execução pelo prazo de 30 (trinta) dias. Não havendo requerimento nesse prazo, o processo será arquivado, sendo possível o posterior desarquivamento caso haja manifestação do(a) credor(a) (art. 478, Código de Normas do Foro Judicial do TJPR – Provimento nº 316/2022).
3. ADVERTÊNCIA de que, em se tratando de condenação de pagar quantia certa, na solicitação de cumprimento de sentença:
3.1. Deverá solicitar a expedição da requisição de Obrigação de Pequeno Valor (OPV) ou Precatório, dependendo do valor da condenação individualizado por credor beneficiário e natureza;
3.2. Deverá instruir o requerimento com cálculo demonstrativo discriminado e atualizado do crédito, respeitados os índices estabelecidos em sentença, bem como especificados eventuais descontos obrigatórios (retenções de contribuição previdenciária e de imposto de renda) (art. 534, CPC);
3.3. Poderá renunciar ao crédito que exceder ao limite de pagamento por meio de OPV, de forma expressa, com a finalidade de enquadramento no limite da requisição de pequeno valor (art. 2º, § 1º, Decreto Judiciário nº 382/2020 do TJPR).
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 07.271.002 MANDADO - INTIMAÇÃO - Solicitar cumprimento de sentença - AUTOR VENCEDOR

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69897651/07.271.002+MANDADO+-+INTIMA%C3%87%C3%83O+-+Solicitar+cumprimento+de+senten%C3%A7a+-+AUTOR+VENCEDOR.docx/999c5a97-3137-12f1-3be2-042035bab448

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial da Fazenda Pública de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. INTIMAÇÃO de que o cumprimento da sentença apenas terá início mediante solicitação formal da parte autora vencedora.
1.1. Após o trânsito em julgado da sentença (ou seja, quando não houver mais recurso pendente de julgamento e a sentença não puder mais ser alterada), o processo aguardará a manifestação sobre o interesse no início da sua execução pelo prazo de 30 (trinta) dias. Não havendo requerimento nesse prazo, o processo será arquivado, sendo possível o posterior desarquivamento, caso haja manifestação do(a) credor(a) (art. 478, Código de Normas do Foro Judicial do TJPR – Provimento nº 316/2022).
2. ADVERTÊNCIA de que, em se tratando de condenação de pagar quantia certa:
2.1. Deverá solicitar a expedição da requisição de Obrigação de Pequeno Valor (OPV) ou Precatório, dependendo do valor da condenação individualizado por credor beneficiário e natureza;
2.2. Deverá instruir o requerimento com cálculo demonstrativo discriminado e atualizado do crédito, respeitados os índices estabelecidos em sentença, bem como especificados eventuais descontos obrigatórios (retenções de contribuição previdenciária e de imposto de renda) (art. 534, CPC);
2.3. Poderá renunciar ao crédito que exceder ao limite de pagamento por meio de OPV, de forma expressa, com a finalidade de enquadramento no limite da requisição de pequeno valor (art. 2º, § 1º, Decreto Judiciário nº 382/2020 do TJPR).
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 07.271.003 MANDADO - INTIMAÇÃO - Cumprimento de Sentença - Apresentação de cálculo - EXEQUENTE

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69897651/07.271.003+MANDADO+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+Apresenta%C3%A7%C3%A3o+de+c%C3%A1lculo+-+EXEQUENTE.docx/da849dee-25bf-b132-ee2b-63da1a523ca5

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial da Fazenda Pública de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. INTIMAÇÃO para apresentar cálculo demonstrativo discriminado e atualizado do crédito (art. 2º, § 1º, Decreto Judiciário nº 382/2020 e art. 11, Decreto Judiciário nº 520/2020, ambos do TJPR), no prazo de 10 (dez) dia úteis, a contar da data do recebimento desta intimação (Enunciado 13, Fonaje Cível).
1.1. O cálculo demonstrativo discriminado e atualizado do crédito deve ser elaborado respeitados os índices estabelecidos em sentença, bem como especificados eventuais descontos obrigatórios (retenções de contribuição previdenciária e de imposto de renda) (art. 534, CPC);
1.2. A expedição da requisição de pagamento será feita na forma de Obrigação de Pequeno Valor (OPV) ou Precatório, dependendo do valor da condenação individualizado por credor beneficiário e natureza;
1.3. Poderá renunciar ao crédito que exceder ao limite de pagamento por meio de Obrigação de Pequeno Valor (OPV), de forma expressa, com a finalidade de enquadramento no limite da requisição de pequeno valor.
2. ADVERTÊNCIA de que, caso não cumprida a intimação, o processo pode ser arquivado, sendo possível o posterior desarquivamento, mediante manifestação do(a) credor(a) (art. 478, Código de Normas do Foro Judicial do TJPR – Provimento nº 316/2022).
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 07.272.001 MANDADO - INTIMAÇÃO - Cumprimento de Sentença - Impugnação - Pagar quantia certa - OPV - EXECUTADO

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69897648/04.272+CARTA+PRECAT%C3%93RIA+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+EXECUTADO.docx/1f0a3883-9a42-a7c4-84db-5bc3bc8b52f4

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Urgente: $mandadoUrgenteFormatado #if( $!mandado.getTipoUrgenciaMandado().getDescricao() != "" )( $!mandado.getTipoUrgenciaMandado().getDescricao() )#end
$!parteSelecionadaPrioridades
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero #if( $cumprimentoCartorio.getDescrevePrazo() != "" )- Prazo para cumprimento: $cumprimentoCartorio.getDescrevePrazo()#end
DEPRECANTE: Sr(a). Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), Estado do Paraná.
DEPRECADO: Sr(a). Juiz(a) de Direito do Juizado Especial da Fazenda Pública de [de/a/o ** NOME DA CIDADE/ESTADO**].
ORIGEM: Autos de $!autos.getClasseProcessual().getDescricao() registrado sob o número $numeroUnicoFormatado, autuado em $dataAutuacao, em que é autor(a) $partesPoloAtivo e réu(ré) $partesPoloPassivo
Referente ao(à) $!parteSelecionada.tipoParteProcesso.descricao: $parteSelecionadaDadosBasicos
OBJETO: PROCEDER à:
1. INTIMAÇÃO para, querendo, impugnar a execução, no prazo de 30 (trinta) dias úteis e nos próprios autos (art. 3º, Decreto Judiciário nº 382/2020 do TJPR), a contar da data do recebimento desta intimação (Enunciado 13, Fonaje Cível).
2. ADVERTÊNCIA de que:
2.1. Não impugnada a execução ou rejeitadas as arguições da parte executada, expedir-se-á requisição de Obrigação de Pequeno Valor (OPV);
2.2. Caso apresente impugnação à execução, deverá indicar os valores das retenções de contribuição previdenciária e de imposto de renda devidos em relação ao valor principal e, se for o caso, em relação aos honorários de sucumbência, sob pena de preclusão;
2.3. Caso alegue excesso de execução (parte exequente pleiteia quantia superior à resultante do título), caberá à parte executada declarar de imediato o valor que entende ser correto, sob pena de não conhecimento da arguição (art. 535, § 2º, CPC).
$assinaturaJuizDireito2
OBSERVAÇÃO: Comunicação expedida em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/, selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando o código $chaveAcessoProcesso. A guarda, sigilo e utilização da chave de acesso ao processo é de responsabilidade do deprecado, assim como sua divulgação.
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
```

---

## 07.272.002 MANDADO - INTIMAÇÃO - Cumprimento de Sentença - Impugnação - Pagar quantia certa - Precatório - EXECUTADO

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69897651/07.272.002+MANDADO+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+Impugna%C3%A7%C3%A3o+-+Pagar+quantia+certa+-+Precat%C3%B3rio+-+EXECUTADO.docx/539a1b24-b883-1d16-378e-047f4c804d94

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
1. INTIMAÇÃO para, querendo, impugnar a execução, no prazo de 30 (trinta) dias úteis e nos próprios autos (art. 535, CPC), a contar da data do recebimento desta intimação (Enunciado 13, Fonaje Cível).
2. ADVERTÊNCIA de que:
2.1. Não impugnada a execução ou rejeitadas as arguições da parte executada, expedir-se-á Precatório em favor da parte exequente (Decreto Judiciário nº 520/2020 do TJPR);
2.2. Caso alegue excesso de execução (parte exequente pleiteia quantia superior à resultante do título), caberá à parte executada declarar de imediato o valor que entende ser correto, sob pena de não conhecimento da arguição (art. 535, § 2º, CPC).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.272.003 MANDADO - INTIMAÇÃO - Cumprimento de Sentença - Apresentar cálculo - OPV - EXECUTADO

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69897651/07.272.003+MANDADO+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+Apresentar+c%C3%A1lculo+-+OPV+-+EXECUTADO.docx/308369e1-4c27-9304-f1b9-a949971298d5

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
1. INTIMAÇÃO para apresentar o cálculo de liquidação da requisição da Obrigação de Pequeno Valor (OPV), no prazo de 30 (trinta) dia úteis (art. 3º-A, Decreto Judiciário nº 382/2020 do TJPR), a contar da data do recebimento desta intimação (Enunciado 13, Fonaje Cível).
1.1. O cálculo de liquidação deve compreender o demonstrativo discriminado e atualizado do crédito, respeitados os índices estabelecidos em sentença, bem como especificados eventuais descontos obrigatórios (retenções de contribuição previdenciária e de imposto de renda) (art. 534, CPC).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.272.004 MANDADO - INTIMAÇÃO - Cumprimento de Sentença - Apresentar cálculo - Precatório - EXECUTADO

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69897651/07.272.004+MANDADO+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+Apresentar+c%C3%A1lculo+-+Precat%C3%B3rio+-+EXECUTADO.docx/e0995c24-3272-dbf5-f14e-574201801349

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
1. INTIMAÇÃO para apresentar o demonstrativo discriminado de cálculo de liquidação do Ofício Precatório, na hipótese de “execução invertida”, no prazo de XX (xxxxx) dias úteis (art. 11, inc. VI-A, Decreto Judiciário nº 520/2020 do TJPR), a contar da data do recebimento desta intimação (Enunciado 13, Fonaje Cível).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.273 MANDADO - INTIMAÇÃO - Obrigação de Fazer - Medicamento

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69897651/07.273+MANDADO+-+INTIMA%C3%87%C3%83O+-+Obriga%C3%A7%C3%A3o+de+Fazer+-+Medicamento.docx/9743ce5d-e20f-36e0-ad0f-ec45ff366d94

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
1. INTIMAÇÃO para, no prazo de $!mandado.getPrazoParte().getDescricao() dias, fornecer e garantir o fornecimento, de forma gratuita, do medicamento [INSERIR NOME E QUANTIDADE DO MEDICAMENTO] ao paciente $partesPoloAtivo().
2. ADVERTÊNCIA de que, em caso de descumprimento da decisão, será imposta pena de multa diária ou sequestro de numerário para aquisição do medicamento equivalente a R$ [INSERIR O VALOR] [valor por extenso].
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.274 MANDADO - INTIMAÇÃO - Obrigação de Fazer - Suspensão de Infração

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69897651/07.274+MANDADO+-+INTIMA%C3%87%C3%83O+-+Obriga%C3%A7%C3%A3o+de+Fazer+-+Suspens%C3%A3o+de+Infra%C3%A7%C3%A3o.docx/0fc6fff8-ae48-3194-0947-8754f22c3be1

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
1. INTIMAÇÃO para, no prazo de $!mandado.getPrazoParte().getDescricao() dias, providenciar a suspensão da penalidade imposta no Auto de Infração [INSERIR DADOS DA INFRAÇÃO], com a consequente suspensão da cassação da Carteira Nacional de Habilitação - CNH da parte reclamante.
2. ADVERTÊNCIA de que, em caso de descumprimento da decisão, será imposta pena de multa diária equivalente a R$ [INSERIR O VALOR DA MULTA DIÁRIA APLICADA] [valor por extenso].
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 07.275 MANDADO - INTIMAÇÃO - Obrigação de Fazer - Transferência de Veículo

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69897651/07.275+MANDADO+-+INTIMA%C3%87%C3%83O+-+Obriga%C3%A7%C3%A3o+de+Fazer+-+Transfer%C3%AAncia+de+Ve%C3%ADculo.docx/119c8dc6-ca3f-f496-7146-e6b8745cb1be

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
1. INTIMAÇÃO para, no prazo de $!mandado.getPrazoParte().getDescricao() dias, providenciar a transferência do veículo [INSERIR DADOS DO VEÍCULO ] para a pessoa de XXX, CPF: XXXXX, conforme decisão anexa.
2. ADVERTÊNCIA de que, em caso de descumprimento da decisão, será imposta pena de multa diária equivalente a R$ [INSERIR O VALOR DA MULTA DIÁRIA APLICADA] [valor por extenso].
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```
