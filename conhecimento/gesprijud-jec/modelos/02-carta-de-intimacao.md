# 02. Carta de Intimação — modelos GESPRIJUD (Juizado Especial Cível)

- Tipo de cumprimento (PROJUDI): Intimação (via postal)
- Tipo de documento: Intimação
- Fonte: https://gesprijud.tjpr.jus.br/quadros-de-modelos-projudi-juizados (coleta em 30/12/2026)
- Texto extraído dos arquivos .docx de consulta. `[cel]` marca conteúdo de célula de tabela; ` / ` separa parágrafos dentro da célula.
- A expedição real deve usar o modelo de mesmo nome no PROJUDI, que pode estar mais atualizado.

---

## TEMPLATE TEMPLATE - CARTA - INTIMAÇÃO - JECÍVEL

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894917/TEMPLATE+-+CARTA+-+INTIMA%C3%87%C3%83O+-+JEC%C3%8DVEL.docx/41b25fd9-4bdf-8e35-9453-ed02266d37bc

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $intimacao.getDescrevePrazo()#end
Destinatário(a): $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos
Por meio desta carta, fica:
1. INTIMADO(A) a participar da $audienciaTipo designada
Data e Hora: $audienciaDataHora
Modalidade: $audienciaModalidade
IMPORTANTE:
a) Em caso de audiência na modalidade virtual (telepresencial), caberá ao(à) interessado(a) providenciar a estrutura técnica necessária (celular ou computador com internet), conforme instruções ao final deste documento;
b) Sendo inviável tecnicamente a participação em audiência telepresencial, deve comparecer presencialmente ao endereço informado no início deste documento, na data e hora marcadas, com antecedência mínima de 30 (trinta) minutos, levando um documento de identificação com foto;
c) Se não puder participar da audiência marcada, entre em contato antecipadamente com a Secretaria do Juizado e solicite a remarcação.
2. ADVERTIDO(A) de que o não comparecimento à audiência sem justificativa anterior ocasionará o arquivamento do processo e a cobrança de custas (Lei nº 18.413/2014).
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

## 02.200 CARTA - INTIMAÇÃO - Genérica

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.200+CARTA+-+INTIMA%C3%87%C3%83O+-+Gen%C3%A9rica.docx/60e6639f-ed35-68f2-946c-4e284d7d9526

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $intimacao.getDescrevePrazo()#end
Destinatário(a): $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos
Por meio desta carta, fica:
1. INTIMADO(A) sobre:
1.1. A decisão/despacho dada pelo(a) Juiz(a) no processo acima indicado, que segue em anexo e determinou: (inserir o conteúdo da decisão);
1.2. O prazo de xx (xxxxxxxxxxx) dias/meses para cumprir a decisão/despacho, a contar da data do recebimento desta carta (Enunciado 13, Fonaje).
2. ADVERTIDO(A) de que, se não houver o cumprimento da decisão, (descrever a consequência).
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado sobre as mudanças de endereço ocorridas no curso do processo. Caso contrário, serão consideradas válidas as intimações enviadas ao local anteriormente indicado.
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 02.201 CARTA - INTIMAÇÃO - Audiência Conciliação ou AIJ - RECLAMANTE

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.201+CARTA+-+INTIMA%C3%87%C3%83O+-+Audi%C3%AAncia+-+RECLAMANTE.docx/0a3093a5-e8da-7a7f-dc5a-6b7efe2bd88f

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $intimacao.getDescrevePrazo()#end
Destinatário(a): $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos
Por meio desta carta, fica:
1. INTIMADO(A) a participar da $audienciaTipo designada
Data e Hora: $audienciaDataHora
Modalidade: $audienciaModalidade
IMPORTANTE:
a) Em caso de audiência na modalidade virtual (telepresencial), caberá ao(à) interessado(a) providenciar a estrutura técnica necessária (celular ou computador com internet), conforme instruções ao final deste documento;
b) Sendo inviável tecnicamente a participação em audiência telepresencial, deve comparecer presencialmente ao endereço informado no início deste documento, na data e hora marcadas, com antecedência mínima de 30 (trinta) minutos, levando um documento de identificação com foto;
c) Se não puder participar da audiência marcada, entre em contato antecipadamente com a Secretaria do Juizado e solicite a remarcação.
2. ADVERTIDO(A) de que o não comparecimento à audiência sem justificativa anterior ocasionará o arquivamento do processo e a cobrança de custas (Lei nº 18.413/2014).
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

## 02.202.001 CARTA - INTIMAÇÃO - Audiência de Instrução e Julgamento - RECLAMADO

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.202+CARTA+-+INTIMA%C3%87%C3%83O+-+Audi%C3%AAncia+-+TESTEMUNHA.docx/23e0c7fc-8a12-cbc9-c752-760ba5caa990

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $intimacao.getDescrevePrazo()#end
Destinatário(a): $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos
Por meio desta carta, fica:
1. INTIMADO(A) a participar da $audienciaTipo designada
Data e Hora: $audienciaDataHora
Modalidade: $audienciaModalidade
IMPORTANTE:
a) Em caso de audiência na modalidade virtual (telepresencial), caberá ao(à) interessado(a) providenciar a estrutura técnica necessária (celular ou computador com internet), conforme instruções ao final deste documento;
b) Sendo inviável tecnicamente a participação em audiência telepresencial, deve comparecer presencialmente ao endereço informado no início deste documento, na data e hora marcadas, com antecedência mínima de 30 (trinta) minutos, levando um documento de identificação com foto;
c) Se não puder participar da audiência marcada, entre em contato antecipadamente com a Secretaria do Juizado e solicite a remarcação.
2. ADVERTIDO(A) de que, em caso de não comparecimento na audiência sem justificativa, ocorrerá o julgamento do processo considerando verdadeiras as informações do(a) reclamante (art. 20, Lei nº 9.099/1995).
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

## 02.202.002 CARTA - INTIMAÇÃO - Audiência de Instrução e Julgamento - TESTEMUNHA

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.202.002+CARTA+-+INTIMA%C3%87%C3%83O+-+Audi%C3%AAncia+de+Instru%C3%A7%C3%A3o+e+Julgamento+-+TESTEMUNHA/2b316f84-48f9-163d-0d84-6574634df485

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $intimacao.getDescrevePrazo()#end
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
2.1. Se verificada a ausência sem justificativa anterior, poderá pagar as despesas do adiamento da audiência (art. 455, § 5º, CPC);
2.2. Se verificada a ausência sem justificativa, será expedido mandado de condução coercitiva, para que o(a) Oficial(a) de Justiça lhe traga à audiência, independentemente de sua vontade;
2.3. O(A) Juiz(a) poderá aplicar multa à testemunha faltosa, sem prejuízo de processo penal por crime de desobediência, e condená-la ao pagamento das custas da diligência do(a) Oficial(a) de Justiça.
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

## 02.203 CARTA - INTIMAÇÃO - Custas não comparecimento em audiência - RECLAMANTE

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.203+CARTA+-+INTIMA%C3%87%C3%83O+-+Custas+n%C3%A3o+comparecimento+em+audi%C3%AAncia+-+RECLAMANTE.docx/589a281e-3c72-ff9c-23a3-06b069e80bd1

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $intimacao.getDescrevePrazo()#end
Destinatário(a): $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos
Por meio desta carta, fica:
1. INTIMADO(A) para:
1.1. Efetuar o pagamento das custas pelo não comparecimento à audiência;
1.2. Cumprir o determinado no item 1.1 no prazo correspondente à data do vencimento da guia de recolhimento de custas em anexo.
2. ADVERTIDO(A) de que, caso não haja o pagamento da guia de custas dentro do prazo, o valor será levado a protesto em cartório, sem prejuízo da inclusão do nome nos órgãos de proteção ao crédito (SPC/SERASA).
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 02.204 CARTA - INTIMAÇÃO - Decisão Liminar

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.204+CARTA+-+INTIMA%C3%87%C3%83O+-+Decis%C3%A3o+Liminar.docx/6298fbf0-a8c8-b3c8-dac1-d6e5c0c04890

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $intimacao.getDescrevePrazo()#end
Destinatário(a): $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos
Por meio desta carta, fica:
1. INTIMADO(A) sobre:
1.1. A decisão dada pelo(a) Juiz(a) no processo acima indicado, que segue em anexo e determinou: (inserir o conteúdo da decisão);
1.2. O prazo de xx (xxxxxx) dias/meses para cumprir a decisão, a contar da data do recebimento desta carta (Enunciado 13, Fonaje).
2. ADVERTIDO(A) de que, se não houver o cumprimento da decisão no prazo, (descrever a consequência).
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 02.205 CARTA - INTIMAÇÃO - Sentença - RECLAMANTE

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.205+CARTA+-+INTIMA%C3%87%C3%83O+-+Senten%C3%A7a+-+RECLAMANTE.docx/9a944af6-adaf-59e5-70ca-32a22141f00b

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
1.2. A possibilidade de recorrer, no prazo de 10 (dez) dias úteis, a contar da data de recebimento desta intimação (Enunciado 13, Fonaje), por meio de advogado(a) e efetuando o pagamento das custas recursais, exceto nos casos de Gratuidade da Justiça (arts. 41 e 42, Lei nº 9.099/1995; Lei nº 18.413/2014).
2. ADVERTIDO(A) de que o decidido em sentença apenas terá seu cumprimento iniciado caso quem ganhou a causa (parte exequente) requeira sua execução.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 02.206 CARTA - INTIMAÇÃO - Sentença - RECLAMADO

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.206+CARTA+-+INTIMA%C3%87%C3%83O+-+Senten%C3%A7a+-+RECLAMADO.docx/da55ce96-d504-6106-c46e-d24d41bc1d4f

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
1.2. A possibilidade de recorrer, no prazo de 10 (dez) dias úteis, a contar da data de recebimento desta intimação, por meio de advogado(a) e efetuando o pagamento das custas recursais, exceto nos casos de Gratuidade da Justiça (arts. 41 e 42, Lei nº 9.099/1995; Lei nº 18.413/2014).
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 02.207 CARTA - INTIMAÇÃO - Cumprimento de Sentença - RECLAMANTE

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.207+CARTA+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+RECLAMANTE.docx/a2404fbb-0a1d-24ec-45ed-0f167aa0bc3c

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $intimacao.getDescrevePrazo()#end
Destinatário(a): $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos
Por meio desta carta, fica:
1. INTIMADO(A) para:
1.1. Entrar em contato com a Secretaria do Juizado para dizer se pretende dar continuidade ao processo com a execução da sentença;
1.2. Cumprir o determinado no item 1.1 no prazo de 15 (quinze) dias úteis, a contar da data do recebimento desta carta (Enunciado 13, Fonaje).
2. ADVERTIDO(A) de que, caso não se manifeste no prazo, o processo será arquivado.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 02.208 CARTA - INTIMAÇÃO - Cumprimento de Sentença - RECLAMADO

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.208+CARTA+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+RECLAMADO.docx/d84210c7-b5bc-438f-0eca-01c41b9b25f0

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $intimacao.getDescrevePrazo()#end
Destinatário(a): $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos
Por meio desta carta, fica:
1. INTIMADO(A) para:
1.1. Efetuar o pagamento do valor da condenação de $processoCivelValorAcao, conforme cálculos em anexo, acrescido de correção monetária e juros moratórios até a data do efetivo pagamento;
1.2. Cumprir o determinado no item 1.1 no prazo de 15 (quinze) dias úteis, a contar da data do recebimento desta carta (Enunciado 13, Fonaje).
2. ADVERTIDO(A) de que:
2.1. Se não ocorrer o pagamento no prazo, haverá o acréscimo de 10% (dez por cento) de multa sobre o valor atualizado da condenação;
2.2. O não pagamento voluntário ocasionará a penhora de bens;
2.3. Poderá apresentar impugnação à execução, no prazo de 15 (quinze) dias úteis, independentemente de penhora ou nova intimação, contados a partir do final do prazo para pagamento (art. 52, Lei nº 9.099/1955 c/c art. 525, CPC).
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 02.209.001 CARTA - INTIMAÇÃO - Execução de Titulo Extrajudicial - Audiência Pós Penhora - EXECUTADO

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.209.001+CARTA+-+INTIMA%C3%87%C3%83O+-+Execu%C3%A7%C3%A3o+de+Titulo+Extrajudicial+-+Audi%C3%AAncia+P%C3%B3s+Penhora+-+EXECUTADO/ec6b22a0-8d4e-912a-1ca3-297694b77111

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $intimacao.getDescrevePrazo()#end
Destinatário(a): $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos
Por meio desta carta, fica:
1. INTIMADO(A) a participar da $audienciaTipo designada nos termos do art. 53 da Lei nº 9.099/1995
Data e Hora: $audienciaDataHora
Modalidade: $audienciaModalidade
IMPORTANTE:
a) Em caso de audiência na modalidade virtual (telepresencial), caberá ao(à) interessado(a) providenciar a estrutura técnica necessária (celular ou computador com internet), conforme instruções ao final deste documento;
b) Sendo inviável tecnicamente a participação em audiência telepresencial, deve comparecer presencialmente ao endereço informado no início deste documento, na data e hora marcadas, com antecedência mínima de 30 (trinta) minutos, levando um documento de identificação com foto;
c) Se não puder participar da audiência marcada, entre em contato antecipadamente com a Secretaria do Juizado e solicite a remarcação.
2. ADVERTIDO(A) de que:
2.1. Nesta audiência, haverá a oportunidade de oferecer resposta à execução por meio de embargos, a respeito de alguma irregularidade na execução (art. 53, § 1º, Lei nº 9.099/1995);
2.2. O não comparecimento à audiência ocasionará a continuação da execução.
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

## 02.209.002 CARTA - INTIMAÇÃO - Execução de Título Extrajudicial - SISBAJUD - Audiência Pós Penhora - EXECUTADO

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.209.002+CARTA+-+INTIMA%C3%87%C3%83O+-+Execu%C3%A7%C3%A3o+de+T%C3%ADtulo+Extrajudicial+-+SISBAJUD+-+Audi%C3%AAncia+P%C3%B3s+Penhora+-+EXECUTADO/e9bffa58-8627-02cc-a535-15863abfc84e

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $intimacao.getDescrevePrazo()#end
Destinatário(a): $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos
Por meio desta carta, fica:
1. INTIMADO(A) de que:
1.1. Houve o bloqueio de valores realizado em sua conta bancária, conforme decisão anexa;
1.2. Há a possibilidade de se manifestar sobre a impenhorabilidade, irregularidade ou excesso de valores bloqueados (art. 854, §§ 2º e 3º, CPC), no prazo de 5 (cinco) dias úteis, a contar da data do recebimento desta intimação (Enunciado 13, Fonaje);
1.3. Não apresentada a manifestação - ou, caso apresentada, seja rejeitada pelo(a) Juiz(a) -, a indisponibilidade será convertida em penhora sem necessidade de lavratura de termo de penhora, sendo os valores bloqueados transferidos para uma conta judicial (Enunciado 140, Fonaje).
2. INTIMADO(A) a participar da $audienciaTipo designada nos termos do art. 53 da Lei nº 9.099/1995
Data e Hora: $audienciaDataHora
Modalidade: $audienciaModalidade
IMPORTANTE:
a) Em caso de audiência na modalidade virtual (telepresencial), caberá ao(à) interessado(a) providenciar a estrutura técnica necessária (celular ou computador com internet), conforme instruções ao final deste documento;
b) Sendo inviável tecnicamente a participação em audiência telepresencial, deve comparecer presencialmente ao endereço informado no início deste documento, na data e hora marcadas, com antecedência mínima de 30 (trinta) minutos, levando um documento de identificação com foto;
c) Se não puder participar da audiência marcada, entre em contato antecipadamente com a Secretaria do Juizado e solicite a remarcação.
3. ADVERTIDO(A) de que:
3.1. Nesta audiência, haverá a oportunidade de oferecer resposta à execução por meio de embargos, a respeito de alguma irregularidade na execução (art. 53, § 1º, Lei nº 9.099/1995);
3.2. O não comparecimento à audiência ocasionará a continuação da execução.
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

## 02.210 CARTA - INTIMAÇÃO - Regularizar Representação - RECLAMANTE

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.210+CARTA+-+INTIMA%C3%87%C3%83O+-+Regularizar+Representa%C3%A7%C3%A3o+-+RECLAMANTE.docx/2daf4212-be47-3ca6-51a7-f399f9d49b63

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $intimacao.getDescrevePrazo()#end
Destinatário(a): $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos
Por meio desta carta, fica:
1. INTIMADO(A):
1.1. A procurar um(a) novo(a) advogado(a) ou solicitar defensor(a) dativo(a), tendo em vista que houve a revogação/renúncia (desistência) do(a) anterior;
1.2. Do prazo de 15 (quinze) dias úteis para cumprir o despacho, a contar da data do recebimento desta carta (Enunciado 13, Fonaje).
2. ADVERTIDO(A) de que:
2.1. Caso o valor da causa seja de até 20 (vinte) salários mínimos, o processo seguirá sem advogado(a), se novo(a) não for constituído(a);
2.2. Caso o valor da causa seja superior a 20 (vinte) salários mínimos - hipótese em que a presença de advogado(a) é obrigatória -, o processo será extinto se não houver o cumprimento da intimação no prazo (art. 76, § 1º, inc. I, CPC).
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 02.211 CARTA - INTIMAÇÃO - Regularizar Representação - RECLAMADO

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.211+CARTA+-+INTIMA%C3%87%C3%83O+-+Regularizar+Representa%C3%A7%C3%A3o+-+RECLAMADO.docx/44229bf3-bd45-b6d8-935f-f03236501785

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $intimacao.getDescrevePrazo()#end
Destinatário(a): $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos
Por meio desta carta, fica:
1. INTIMADO(A):
1.1. A procurar um(a) novo(a) advogado(a) ou solicitar defensor(a) dativo(a), tendo em vista que houve a revogação/renúncia (desistência) do(a) anterior;
1.2. Do prazo de 15 (quinze) dias para cumprir o despacho, a contar da data do recebimento desta carta (Enunciado 13, Fonaje).
2. ADVERTIDO(A) de que:
2.1. Caso o valor da causa seja de até 20 (vinte) salários mínimos, o processo seguirá sem advogado(a), se novo(a) não for constituído(a);
2.2. Caso o valor da causa seja superior a 20 (vinte) salários mínimos - hipótese em que a presença de advogado(a) é obrigatória -, o(a) reclamado(a) poderá ser considerado(a) revel, ou seja, que deixou de comparecer no processo para se defender, se não houver o cumprimento da intimação no prazo (art. 76, § 1º, inc. II, CPC; art. 20, Lei nº 9.099/1995).
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 02.212 CARTA - INTIMAÇÃO - Prosseguimento - RECLAMANTE

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.212+CARTA+-+INTIMA%C3%87%C3%83O+-+Prosseguimento+-+RECLAMANTE.docx/137b3c30-4309-8f3a-c4ce-386826f739e1

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $intimacao.getDescrevePrazo()#end
Destinatário(a): $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos
Por meio desta carta, fica:
1. INTIMADO(A) para:
1.1. Dar prosseguimento ao processo, se ainda for do seu interesse;
1.2. Cumprir o determinado no item 1.1 no prazo de 5 (cinco) dias úteis, a contar da data do recebimento desta carta (Enunciado 13, Fonaje).
2. ADVERTIDO(A) de que, se não houver manifestação no prazo, o processo poderá será extinto (art. 485, § 1º, CPC).
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 02.213 CARTA - INTIMAÇÃO - Alvará ou Saque - RECLAMANTE

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.213+CARTA+-+INTIMA%C3%87%C3%83O+-+Alvar%C3%A1+ou+Saque+-+RECLAMANTE.docx/1c0273bf-70c5-3a70-688a-db338239b90d

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $intimacao.getDescrevePrazo()#end
Destinatário(a): $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos
Por meio desta carta, fica:
1. INTIMADO(A):
1.1. A entrar em contato com a Secretaria do Juizado para dizer como prefere que seja recebido o valor obtido no processo: transferência para conta bancária a ser indicada pelo(a) destinatário(a), ou retirada presencial (saque) em agência da Caixa Econômica Federal;
1.2. De que, caso escolha pela transferência do valor, deverá informar à Secretaria do Juizado os seguintes dados bancários:
- Nome do banco destinatário da transferência;
- Nº da conta;
- Nº da agência;
- Nº da operação (somente para contas da Caixa Econômica Federal);
- Nome do titular da referida conta; e
- Nº do CPF/CNPJ do titular da conta.
2. ADVERTIDO(A) do prazo de 5 (cinco) dias úteis para manifestar-se sobre o item 1, a contar da data do recebimento desta carta (Enunciado 13, Fonaje).
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 02.214 CARTA - INTIMAÇÃO - Leilão

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.214+CARTA+-+INTIMA%C3%87%C3%83O+-+Leil%C3%A3o+-+EXEQUENTE.docx/c85024c1-665d-c712-ddbb-b245b67bbd8a

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $intimacao.getDescrevePrazo()#end
Destinatário(a): $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos
Por meio desta carta, fica:
INTIMADO(A) de que o leilão (tentativa de venda) do(s) bem(ns) penhorado(s) no processo foi agendado para as seguintes datas:
1º Leilão: dia XX/XX/XXXX, às XX:XX
2º Leilão: dia XX/XX/XXXX, às XX:XX
Segue anexa manifestação do leiloeiro.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 02.225 CARTA - INTIMAÇÃO - Cumprimento de Sentença - Bloqueio SISBAJUD

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.225+CARTA+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+Bloqueio+SISBAJUD.docx/d286f328-16ea-3616-57f6-499b00070c24

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $intimacao.getDescrevePrazo()#end
Destinatário(a): $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos
Por meio desta carta, fica:
1. INTIMADO(A) de que:
1.1. Houve o bloqueio de valores realizado em sua conta bancária, conforme decisão anexa;
1.2. Há a possibilidade de se manifestar sobre a impenhorabilidade, irregularidade ou excesso de valores bloqueados (art. 854, §§ 2º e 3º, CPC), no prazo de 5 (cinco) dias úteis, a contar da data do recebimento desta intimação (Enunciado 13, Fonaje);
1.3. Não apresentada a manifestação - ou, caso apresentada, seja rejeitada pelo(a) Juiz(a) -, a indisponibilidade será convertida em penhora sem necessidade de lavratura de termo de penhora, sendo os valores bloqueados transferidos para uma conta judicial (Enunciado 140, Fonaje);
1.4. Convertida a indisponibilidade em penhora, poderá apresentar impugnação à penhora, no prazo de 15 (quinze) dias úteis, contados de sua intimação (art. 525, § 11, CPC).
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 02.226 CARTA - INTIMAÇÃO - Cumprimento de Sentença - Penhora no Rosto dos Autos

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.226+CARTA+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+Penhora+no+Rosto+dos+Autos.docx/35bb76ac-4e35-1b61-bd14-d2810a63e284

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $intimacao.getDescrevePrazo()#end
Destinatário(a): $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos
Por meio desta carta, fica:
1. INTIMADO(A) de que:
1.1. Houve a penhora, conforme decisão e Termo de Penhora anexos, realizada NO ROSTO DOS AUTOS de nº XXXXXXX-XX.XXXX.X.XX.XXXX, em trâmite na XXª Vara de XXX da Comarca de Xxxxx, no valor de R$ XXX,XX (xxxx reais e xxxxxxxx centavos) sobre crédito a ser recebido naquele processo (art. 860, CPC);
1.2. Poderá apresentar impugnação à penhora, no prazo de 15 (quinze) dias úteis, contados de sua intimação (art. 525, § 11, CPC).
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 02.227 CARTA - INTIMAÇÃO - Cumprimento de Sentença - Penhora de Bem Imóvel por termo

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.227+CARTA+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+Penhora+de+Bem+Im%C3%B3vel+por+termo.docx/10a7ba32-114f-7424-6b9c-e1e6e90921b8

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $intimacao.getDescrevePrazo()#end
Destinatário(a): $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos
Por meio desta carta, fica:
1. INTIMADO(A) de que:
1.1. Houve a penhora, conforme decisão e Termo de Penhora anexos, do imóvel de matrícula nº XXXXXX, registrado ao Xº Serviço de Registro de Imóveis da Comarca de XXXXXXX, e de propriedade de $parteSelecionadaDadosBasicos.
1.2. Poderá apresentar impugnação à penhora, no prazo de 15 (quinze) dias úteis, contados de sua intimação (art. 525, § 11, CPC).
2. CIENTIFICADO(A) de que o(a) executado(a) fica como depositário(a) do(s) bem(ns) penhorado(s) (arts. 838, inc. IV, e 840, CPC) e da responsabilidade cabível ao depositário infiel (art. 161, parágrafo único, CPC).
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 02.228 CARTA - INTIMAÇÃO - Cumprimento de Sentença - Penhora de Veículo por termo

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.228+CARTA+-+INTIMA%C3%87%C3%83O+-+Cumprimento+de+Senten%C3%A7a+-+Penhora+de+Ve%C3%ADculo+por+termo.docx/77368181-c745-9dd6-8a9a-1d7d7f22bb0a

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $intimacao.getDescrevePrazo()#end
Destinatário(a): $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos
Por meio desta carta, fica:
1. INTIMADO(A):
1.1. Da penhora realizada sobre o(s) veículo(s) restrito(s) no sistema Renajud e descrito abaixo, conforme Termo de Penhora em anexo (art. 845, § 1º, CPC), vez que não houve pagamento voluntário do valor da condenação (art. 52, Lei nº 9.099/1995 c/c art. 525, CPC);
1.2. De que poderá apresentar impugnação à penhora, no prazo de 15 (quinze) dias úteis, contados de sua intimação (art. 525, § 11, CPC).
Dados do veículo
Renavam: [inserir]
Marca/Modelo: [inserir]
Placa: [inserir]
Ano fabricação/modelo: [inserir]
Cor: [inserir]
2. CIENTIFICADO de que o(a) executado(a) fica como depositário(a) do(s) bem(ns) penhorado(s) (arts. 838, inc. IV, e 840, CPC) e da responsabilidade cabível ao depositário infiel (art. 161, parágrafo único, CPC).
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 02.230 CARTA - INTIMAÇÃO - Impugnação à Contestação

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.230+CARTA+-+INTIMA%C3%87%C3%83O+-+Impugna%C3%A7%C3%A3o+%C3%A0+Contesta%C3%A7%C3%A3o.docx/57ca0434-705a-f5c9-9cbf-12103073db16

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $intimacao.getDescrevePrazo()#end
Destinatário(a): $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos
Por meio desta carta, fica:
1. INTIMADO(A) para:
1.1. Apresentar impugnação à contestação (isto é, manifestar-se sobre a defesa apresentada pela parte ré), se houver interesse;
1.2. Cumprir o determinado no item 1.1 no prazo de 15 (quinze) dias úteis, a contar da data do recebimento desta carta (Enunciado 13, Fonaje).
2. ADVERTIDO(A) de que o processo seguirá normalmente caso não haja manifestação.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 02.232 CARTA - INTIMAÇÃO - Sentença de Extinção - Condenação em Custas (art. 51) - RECLAMANTE

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.232+CARTA+-+INTIMA%C3%87%C3%83O+-+Senten%C3%A7a+de+Extin%C3%A7%C3%A3o+-+Condena%C3%A7%C3%A3o+em+Custas+%28art.+51%29+-+RECLAMANTE.docx/ea9b6642-058a-469e-792d-5e58418d9e05

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $intimacao.getDescrevePrazo()#end
Destinatário(a): $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos
Por meio desta carta, fica:
1. INTIMADO(A) sobre:
1.1. O conteúdo da sentença de extinção (em anexo), dada pelo(a) Juiz(a) no processo acima indicado, em razão do não comparecimento à audiência (art. 51, Lei nº 9.099/1995);
1.2. A possibilidade de recorrer, no prazo de 10 (dez) dias úteis, a contar da data de recebimento desta intimação (Enunciado 13, Fonaje), por meio de advogado(a) e efetuando o pagamento das custas recursais, exceto nos casos de Gratuidade da Justiça (arts. 41 e 42, Lei nº 9.099/1995; Lei nº 18.413/2014).
2. ADVERTIDO(A) de que:
2.1. São devidas custas processuais em razão da extinção do processo motivada pelo não comparecimento do autor à audiência;
2.2. Após o trânsito em julgado (ou seja, quando não couber mais recurso e a sentença não puder mais ser alterada), a Secretaria do Juizado emitirá as guias e notificará o(a) autor(a) para efetuar o pagamento das custas, no prazo de 15 (quinze) dias (art. 25, Instrução Normativa TJPR nº 01/2015).
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 02.233 CARTA - INTIMAÇÃO - Sentença de Homologação

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.233+CARTA+-+INTIMA%C3%87%C3%83O+-+Senten%C3%A7a+de+Homologa%C3%A7%C3%A3o.docx/cbd262e6-feb4-2b2b-4789-af641012e001

```text
formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $intimacao.getDescrevePrazo()#end
Destinatário(a): $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos
Por meio desta carta, fica:
1. INTIMADO(A) do conteúdo da sentença de homologação do acordo (em anexo) aceito pelo(a) Juiz(a) no processo acima indicado.
2. ADVERTIDO(A) de que:
2.1. O processo será arquivado;
2.2. Em caso de não cumprimento do acordo, poderá ser solicitado seu desarquivamento e o cumprimento judicial pelo credor, sendo intimado o devedor executado para pagar o débito.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 02.234 CARTA - INTIMAÇÃO - Contrarrazões - Recurso Inominado

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.234+CARTA+-+INTIMA%C3%87%C3%83O+-+Contrarraz%C3%B5es+-+Recurso+Inominado.docx/f61597d4-eadd-8479-bb07-58bb36154fa9

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $intimacao.getDescrevePrazo()#end
Destinatário(a): $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos
Por meio desta carta, fica:
1. INTIMADO(A) de que houve apresentação de recurso contra a sentença, pela parte contrária.
1.1. Se houver interesse, poderá apresentar resposta ao recurso (contrarrazões) interposto pela parte contrária;
1.2. Caso decida apresentar resposta ao recurso, deverá constituir advogado(a) (art. 41, § 2º, Lei nº 9.099/1995);
1.3. O prazo para cumprir o determinado no item 1.1 será de 10 (dez) dias úteis, a contar da data do recebimento desta carta (Enunciado 13, Fonaje).
2. ADVERTIDO(A) de que, apresentada ou não a resposta ao recurso, o processo seguirá para análise da Turma Recursal.
MUDOU DE ENDEREÇO? É preciso comunicar à Secretaria do Juizado as mudanças de endereço ocorridas durante o processo. Caso contrário, as intimações enviadas ao endereço antigo, informado no processo, serão consideradas válidas (art. 19, § 2º, Lei nº 9.099/1995).
POSSUI DÚVIDAS? Caso necessário, a Secretaria pode ser contatada de segunda à sexta-feira, das 12:00 às 18:00, por meio de uma das seguintes formas: a) balcão virtual acessível ao endereço https://www.tjpr.jus.br/endereco-de-orgaos-do-judiciario; b) aplicativo de mensagens WhatsApp (utilize o número de telefone informado ao início deste documento); c) telefone ou e-mail informados ao início deste documento; d) comparecimento ao endereço físico da Secretaria.
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Comunicação expedida em conformidade com documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/. Caso sejam anexados documentos à presente comunicação, estes poderão ser visualizados no endereço eletrônico informado selecionando no menu a opção ‘Consulta via Chave de Validação’ e utilizando a chave identificadora (código de acesso) fornecida na contrafé desta comunicação. O conteúdo integral do processo poderá ser acessado, dependendo do seu nível de sigilo e do(a) destinatário(a) desta comunicação, por meio de senha de acesso pessoal ao sistema Projudi, que deverá ser solicitada à Secretaria do Juizado.
```

---

## 02.244 CARTA - INTIMAÇÃO - Audiência Conciliação - RECLAMADO P. FÍSICA

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.244+CARTA+-+INTIMA%C3%87%C3%83O+-+Audi%C3%AAncia+Concilia%C3%A7%C3%A3o+-+RECLAMADO+P.+F%C3%8DSICA.docx/051e2cf5-94be-0aec-88ea-2476516a5ef1

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $intimacao.getDescrevePrazo()#end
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
2.1. Não participar da audiência e não justificar o motivo poderá ocasionar o julgamento do processo considerando verdadeiras as informações do(a) reclamante (art. 18, § 1º, Lei nº 9.099/1995);
2.2. Caso não tenha acordo na audiência de conciliação, a ação poderá ser julgada antecipadamente ou, se for o caso, ser marcada uma audiência de instrução e julgamento, onde serão ouvidas testemunhas e apresentadas outras provas (art. 28, Lei nº 9.099/1995);
2.3. Não é necessária a assistência por advogado(a) na audiência de conciliação (Enunciado 36, Fonaje).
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

## 02.245 CARTA - INTIMAÇÃO - Audiência Conciliação - RECLAMADO P. JURÍDICA

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894917/02.245+CARTA+-+INTIMA%C3%87%C3%83O+-+Audi%C3%AAncia+Concilia%C3%A7%C3%A3o+-+RECLAMADO+P.+JUR%C3%8DDICA.docx/20671f0a-6c5a-4da4-ff80-0772e3d33b5b

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA de INTIMAÇÃO
#if( $cumprimentoCartorio.getDescrevePrazo() != "" ) Prazo: $intimacao.getDescrevePrazo()#end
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
3.1. Não participar da audiência e não justificar o motivo poderá ocasionar o julgamento do processo considerando verdadeiras as informações do(a) reclamante (art. 18, § 1º, Lei nº 9.099/1995);
3.2. Pessoa jurídica ou titular de firma individual poderá ser representado(a) por preposto credenciado, munido de carta de preposição com poderes para transigir (fazer acordo), sem haver necessidade de vínculo empregatício (art. 9º, § 4º, Lei nº 9.099/1995);
3.3. Caso não tenha acordo na audiência de conciliação, a ação poderá ser julgada antecipadamente ou, se for o caso, ser marcada uma audiência de instrução e julgamento, onde serão ouvidas testemunhas e apresentadas outras provas (art. 28, Lei nº 9.099/1995);
3.4. Tratando-se de relação de consumo, adverte-se que poderá ser determinada a inversão do ônus da prova, conforme o art. 6º, inc. VIII, do Código de Defesa do Consumidor;
3.5. Não é necessária a assistência por advogado(a) na audiência de conciliação. (Enunciado 36, Fonaje).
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
