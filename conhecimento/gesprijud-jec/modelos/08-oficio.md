# 08. Ofício — modelos GESPRIJUD (Juizado Especial Cível)

- Tipo de cumprimento (PROJUDI): Ofício
- Tipo de documento: Ofício
- Fonte: https://gesprijud.tjpr.jus.br/quadros-de-modelos-projudi-juizados (coleta em 30/12/2026)
- Texto extraído dos arquivos .docx de consulta. `[cel]` marca conteúdo de célula de tabela; ` / ` separa parágrafos dentro da célula.
- A expedição real deve usar o modelo de mesmo nome no PROJUDI, que pode estar mais atualizado.

---

## TEMPLATE TEMPLATE - OFÍCIO – JECÍVEL

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894930/TEMPLATE+-+OF%C3%8DCIO.docx/e9be4d7c-cfe8-185d-72c7-42f314575057

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Ao(À) [nome do cargo ou de tratamento, se houver]
[Nome do Departamento, Entidade, Setor destinatário]
[ Endereço físico ***OU*** Ofício enviado por meio eletrônico (xxxxx@xxxx.xxx) ]
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero
Prezado(a) Senhor(a),
Atendendo ao contido nos autos supracitados, solicito que [ INSERIR FINALIDADE ], tudo em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/.
Atenciosamente,
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Solicita-se a gentileza de que eventual resposta seja enviada por meio eletrônico para o endereço informado no cabeçalho deste ofício, ou pelo sistema mensageiro/malote digital, caso tenha acesso, com a comprovação do cumprimento da determinação judicial e indicação do número do processo ou número do cumprimento.
```

---

## 08.200 OFÍCIO - Genérico

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894930/08.200+OF%C3%8DCIO+-+Gen%C3%A9rico.docx/c8e20935-fe01-7519-4f46-92925087cf7d

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Ao(À) [nome do cargo ou de tratamento, se houver]
[Nome do Departamento, Entidade, Setor destinatário]
[ Endereço físico ***OU*** Ofício enviado por meio eletrônico (xxxxx@xxxx.xxx) ]
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero
Prezado(a) Senhor(a),
Atendendo ao contido nos autos supracitados, solicito que [ INSERIR FINALIDADE ], tudo em conformidade com os documentos acessíveis pelo sistema Projudi no endereço eletrônico https://projudi.tjpr.jus.br/projudi/.
Atenciosamente,
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Solicita-se a gentileza de que eventual resposta seja enviada por meio eletrônico para o endereço informado no cabeçalho deste ofício, ou pelo sistema mensageiro/malote digital, caso tenha acesso, com a comprovação do cumprimento da determinação judicial e indicação do número do processo ou número do cumprimento.
```

---

## 08.202 OFÍCIO - OUTRAS ENTIDADES - Busca de endereço

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894930/08.202+OF%C3%8DCIO+-+OUTRAS+ENTIDADES+-+Busca+de+endere%C3%A7o.docx/bd1577c6-9350-fc00-4ce5-dd426ccf8285

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Ao(À) [nome do cargo ou de tratamento, se houver]
[Nome do Departamento, Entidade, Setor destinatário]
[ Endereço físico ***OU*** Ofício enviado por meio eletrônico (xxxxx@xxxx.xxx) ]
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero
Prezado(a) Senhor(a),
Atendendo ao contido nos autos acima, solicito que informe a este juízo o endereço atualizado de $parteSelecionadaDadosNascimento, a fim de instruir a presente ação.
Atenciosamente,
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Solicita-se a gentileza de que eventual resposta seja enviada por meio eletrônico para o endereço informado no cabeçalho deste ofício, ou pelo sistema mensageiro/malote digital, caso tenha acesso, com a comprovação do cumprimento da determinação judicial e indicação do número do processo ou número do cumprimento.
```

---

## 08.210 OFÍCIO - TABELIONATO - Protesto

Arquivo: https://gesprijud.tjpr.jus.br/documents/d/gesprijud/08-210-oficio-tabelionato-protesto-1

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Ao(À) Sr(a). Tabelião(ã)
Xº Tabelionato de Protesto da Comarca de XXXXXXX
[ Endereço físico ***OU*** Ofício enviado por meio eletrônico (xxxxx@xxxx.xxx) ]
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero
Prezado(a) Senhor(a) Tabelião(ã),
Atendendo ao contido nos autos supracitados, requisito a Vossa Senhoria que tome as providências necessárias para proceder, no prazo de 3 (três) dias úteis, [***escolher uma das opções abaixo***]
(i) à AVERBAÇÃO DA SUSTAÇÃO/SUSPENSÃO do protesto do título descrito conforme decisão judicial que segue anexa, até a posterior determinação deste Juízo.
(ii) ao CANCELAMENTO DO REGISTRO do protesto do título descrito conforme decisão judicial que segue anexa.
(iii) ao REESTABELECIMENTO do protesto do título descrito conforme decisão judicial que segue anexa, até a posterior determinação deste Juízo.
Requerido(a): $parteSelecionadaDadosCompletos
Dados do Protesto:
Distribuição/Protocolo: XXX
Espécie: XXX
Número: XXX
Valor: R$  XXX,XX (valor por extenso)
Decisão de Sustação/Suspensão/Cancelamento:
Nome do(a) Juiz(a): $!autos.getJuizResponsavel().getNome()
Órgão Prolator: $vara.getDescricao()
Data da Decisão: XX/XX/202X
Data do Trânsito em Julgado: $autosDataTransitoJulgado
Além disso, deverá aguardar o comparecimento da parte interessada para o recolhimento dos emolumentos devidos ao cancelamento do registro do protesto no prazo de XX (xxxxx) dias.
Atenciosamente,
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Solicita-se a gentileza de que eventual resposta seja enviada por meio eletrônico para o endereço informado no cabeçalho deste ofício, ou pelo sistema mensageiro/malote digital, caso tenha acesso, com a comprovação do cumprimento da determinação judicial e indicação do número do processo ou número do cumprimento.
```

---

## 08.212 OFÍCIO - OUTRO JUIZO - Alteração de titularidade de conta (Juiz)

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894930/08.212+OF%C3%8DCIO+-+OUTRO+JUIZO+-+Altera%C3%A7%C3%A3o+de+titularidade+de+conta+%28Juiz%29.docx/b7255cf1-1812-a03f-aca8-0d987e1257fe

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Ao(À) Sr.(a) Juiz(íza) de Direito da xxª Vara XXX da Comarca de XXXX, Estado do/a XXXXX
Ofício enviado por meio eletrônico (Sistema Mensageiro ou Malote Digital)
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero
Senhor(a) Juiz(a),
Atendendo ao contido nos autos supracitados, solicito que Vossa Excelência oficie à Caixa Econômica Federal (agência XXXX), para que altere a vinculação da Conta Judicial nº XXXX 040 XXXXX-X, referente aos autos nº $autos.getNumeroUnicoFormatado(), da xxª Vara XXX da Comarca de XXXX para esta(e) $juizo.getDescricao(), [***inserir razão da alteração, que não pode ser repasse de custas regulado pela IN nº 20/2018***, ex: eis que houve equívoco no preenchimento da guia de recolhimento; a fim de possibilitar o levantamento de valores vinculados aos autos em epígrafe.]
Atenciosamente,
$assinaturaJuizDireito2
OBSERVAÇÃO: Solicita-se a gentileza de que eventual resposta seja enviada por meio eletrônico para o endereço informado no cabeçalho deste ofício, ou pelo sistema mensageiro/malote digital, caso tenha acesso, com a comprovação do cumprimento da determinação judicial e indicação do número do processo ou número do cumprimento.
```

---

## 08.213 OFÍCIO - OUTRO JUÍZO - Penhora no rosto dos autos (Juiz)

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894930/08.213+OF%C3%8DCIO+-+OUTRO+JU%C3%8DZO+-+Penhora+no+rosto+dos+autos+%28Juiz%29.docx/d7a1dc0b-5880-ee9e-9b3d-97a4e74ff715

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Ao(À) Sr.(a) Juiz(íza) de Direito da xxª Vara XXX da Comarca de XXXX, Estado do/a XXXXX
Ofício enviado por meio eletrônico (Sistema Mensageiro ou Malote Digital)
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero
Senhor(a) Juiz(a),
Atendendo ao contido nos autos supracitados, solicito que Vossa Excelência adote as providências necessárias no sentido de fazer constar a PENHORA NO ROSTO DOS AUTOS de nº XXXXXX, deferida em XX/XX/202X (movimento Projudi XX.1) no valor de R$ XXX,XX (xxxx reais e xxxxxxxx centavos) sobre o crédito a ser percebido por $partesPolo tivo, nos autos de $!autos.getClasseProcessual().getDescricao() nº $autos.getNumeroUnicoFormatado(), movida por $partesAtivasDocumentos, em face de $partesPassivasDocumentos.
****ENVIAR EM ANEXO DECISÃO E PLANILHA SE HOUVER****
Segue em anexo a decisão proferida e cálculo atualizado.
Atenciosamente,
$assinaturaJuizDireito2
OBSERVAÇÃO: Solicita-se a gentileza de que eventual resposta seja enviada por meio eletrônico para o endereço informado no cabeçalho deste ofício, ou pelo sistema mensageiro/malote digital, caso tenha acesso, com a comprovação do cumprimento da determinação judicial e indicação do número do processo ou número do cumprimento.
```

---

## 08.214 OFÍCIO - OUTRO JUÍZO - Informa anotação de penhora no rosto dos autos (Juiz)

Arquivo: https://gesprijud.tjpr.jus.br/documents/d/gesprijud/08-214-oficio-outro-juizo-informa-anotacao-de-penhora-no-rosto-dos-autos

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Ao(À) Sr.(a) Juiz(a) de Direito xxª Vara XXX da Comarca de XXXX, Estado do/a XXXXX
Ofício enviado por meio eletrônico (Sistema Mensageiro ou Malote Digital)
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero
Senhor(a) Juiz(a),
Em resposta ao Ofício nº XXX recebido na data de XX/XX/202X, extraído dos autos nº XXXXXXXXX, em trâmite perante o juízo da XXª Vara XXX da Comarca de XXXX, informo que foi ANOTADA A PENHORA NO ROSTO DOS AUTOS de $!autos.getClasseProcessual().getDescricao(), nº $autos.getNumeroUnicoFormatado(), movida por $partesAtivasDocumentos, em face de $partesPassivasDocumentos, conforme solicitado.
Segue em anexo a comprovação do registro da anotação realizada.
Atenciosamente,
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Solicita-se a gentileza de que eventual resposta seja enviada por meio eletrônico para o endereço informado no cabeçalho deste ofício, ou pelo sistema mensageiro/malote digital, caso tenha acesso, com a comprovação do cumprimento da determinação judicial e indicação do número do processo ou número do cumprimento.
```

---

## 08.215 OFÍCIO - OUTRO JUÍZO - Solicita resultado de leilão e reserva de valor

Arquivo: https://gesprijud.tjpr.jus.br/documents/d/gesprijud/08-215-oficio-outro-juizo-solicita-resultado-de-leilao-e-reserva-de-valor

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Ao(À) Sr(a) Escrivão(ã) / Chefe de Secretaria da xxª Vara XXX da Comarca de XXXX, Estado do/a XXXXX
Ofício enviado por meio eletrônico (Sistema Mensageiro ou Malote Digital)
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero
Prezado(a) Senhor(a),
Atendendo ao contido nos autos, e tendo em vista a notícia de leilão nos autos de nº XXXXXX, em trâmite nesse juízo, solicito informações sobre o resultado deste, bem como sobre o resguardo de valores suficientes à quitação deste executivo de $!autos.getClasseProcessual().getDescricao() nº $autos.getNumeroUnicoFormatado(), conforme documentos anexos.
Atenciosamente,
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Solicita-se a gentileza de que eventual resposta seja enviada por meio eletrônico para o endereço informado no cabeçalho deste ofício, ou pelo sistema mensageiro/malote digital, caso tenha acesso, com a comprovação do cumprimento da determinação judicial e indicação do número do processo ou número do cumprimento.
```

---

## 08.216 OFÍCIO - CEF - Transferir depósito judicial a outro Juízo (Juiz)

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894930/08.216+OF%C3%8DCIO+-+CEF+-+Transferir+dep%C3%B3sito+judicial+%C3%A0+outro+Ju%C3%ADzo+%28Juiz%29.docx/a72e6846-566a-3ff0-7b47-d957369eea79

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Ao(À) Sr.(a) Gerente
CAIXA ECONÔMICA FEDERAL
Ofício enviado por meio eletrônico
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero
Senhor(a) Juiz(a),
Atendendo ao contido nos autos supracitados, solicito que seja enviada a quantia disponível na Conta Judicial XXXX 040 XXXX, referente ao depósito judicial realizado aos autos nº $autos.getNumeroUnicoFormatado(), desta(e) $juizo.getDescricao() para uma conta judicial a ser aberta por essa agência bancária sob titularidade da XXª Vara XXX da Comarca de XXXXXXX.
Informo, ainda, que os autos de destino são o de nº XXXX, tendo como exequente(s) XXXXX, CNPJ nº xxxxxxx, e executado(s) xxxxxxxxxxxxxxx, CPF/CNPJ nº xxxxxxx.
Atenciosamente,
$assinaturaJuizDireito2
OBSERVAÇÃO: Solicita-se a gentileza de que eventual resposta seja enviada por meio eletrônico para o endereço informado no cabeçalho deste ofício, ou pelo sistema mensageiro/malote digital, caso tenha acesso, com a comprovação do cumprimento da determinação judicial e indicação do número do processo ou número do cumprimento.
```

---

## 08.217.000 OFÍCIO - CEF - Corrigir cadastro de conta judicial (Juiz)

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894930/08.217.000+OF%C3%8DCIO+-+CEF+-+Corrigir+cadastro+de+conta+judicial+%28Juiz%29.docx/50a853d5-2c95-6f59-7a50-31be8478430c

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Ao(À) Sr.(a) Gerente
CAIXA ECONÔMICA FEDERAL
Ofício enviado por meio eletrônico
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero
Senhor(a) Juiz(a),
Atendendo ao contido nos autos supracitados, solicito que promova a correção do cadastro da conta judicial nº XXXX/040/XXXXX para que passe a conter os dados do processo judicial acima indicado, a fim de possibilitar a correta anotação do depósito judicial no Sistema Projudi.
Atenciosamente,
$assinaturaJuizDireito2
OBSERVAÇÃO: Solicita-se a gentileza de que eventual resposta seja enviada por meio eletrônico para o endereço informado no cabeçalho deste ofício, ou pelo sistema mensageiro/malote digital, caso tenha acesso, com a comprovação do cumprimento da determinação judicial e indicação do número do processo ou número do cumprimento.
```

---

## 08.217.001 OFÍCIO - CEF - Solicitação de informação sobre conta migrada

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894930/08.217.001+OF%C3%8DCIO+-+CEF+-+Solicita%C3%A7%C3%A3o+de+informa%C3%A7%C3%A3o+sobre+conta+migrada.docx/38dc18a8-63af-1524-fd5e-ee477dadbcc5

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Ao(À) Sr.(a) Gerente
CAIXA ECONÔMICA FEDERAL
Ofício enviado por meio eletrônico
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero
Prezado(a) Gerente,
Pelo presente ofício, solicito informações, dentro do prazo de XX (xxxxx) dias, sobre o nº da conta judicial da Caixa Econômica Federal para a qual migrou o depósito (em anexo), realizado no Banco do Brasil, referente aos autos de nº $autos.getNumeroUnicoFormatado() (nº antigo XXXX/XXXX), vinculado à Xª Vara da XXX da Comarca de XXX e à antiga conta judicial nº XXX, no valor de R$ XXX,XX (valor por extenso), para a devida instrução do feito.
Atenciosamente,
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Solicita-se a gentileza de que eventual resposta seja enviada por meio eletrônico para o endereço informado no cabeçalho deste ofício, ou pelo sistema mensageiro/malote digital caso tenha acesso, com a comprovação do cumprimento da determinação judicial e indicação do número do processo ou número do cumprimento.
```

---

## 08.221.002 OFÍCIO - SCPC - Informações históricas

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894930/08.221.002+OF%C3%8DCIO+-+SCPC+-+Informa%C3%A7%C3%B5es+hist%C3%B3ricas.docx/d2f7b05b-52f0-2dec-497e-91e03be778e4

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Ao(À) Sr.(a) Diretor(a)
Serviço Central de Proteção ao Crédito (SCPC) - Boa Vista Serviços S/A
Ofício enviado por meio eletrônico (scpc@boavistaserviços.com.br)
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero
Prezado(a) Senhor(a),
Atendendo ao contido nos autos supracitados, solicito informações sobre inclusões e exclusões já realizadas no banco de dados do SCPC nos últimos 5 anos, em nome da(s) pessoa(s) abaixo indicada(s), no prazo de XX (por extenso) dias.
[cel] Nome
[cel] $parteSelecionadaNome
[cel] CPF/CNPJ
[cel] $parteSelecionadaCPF
[cel] Processo n°
[cel] $numeroUnicoFormatado
[cel] Juiz
[cel] $!autos.getJuizResponsavel().getNome()
[cel] Ofício n°
[cel] $cumprimentoNumero
[cel] Vara
[cel] $processo.getVara().getDescricao()
[cel] Comarca
[cel] $comarca
[cel] UF
[cel] Paraná
Atenciosamente,
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Solicita-se a gentileza de que eventual resposta seja enviada por meio eletrônico para o endereço informado no cabeçalho deste ofício, ou pelo sistema mensageiro/malote digital, caso tenha acesso, com a comprovação do cumprimento da determinação judicial e indicação do número do processo ou número do cumprimento.
```

---

## 08.225 OFÍCIO - INSTITUIÇÃO FINANCEIRA - Informa penhora financeira e solicita informações sobre alienação fiduciária

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894930/08.225+OF%C3%8DCIO+-+INSTITUI%C3%87%C3%83O+FINANCEIRA+-+Informa+penhora+financeira+e+solicita+informa%C3%A7%C3%B5es+sobre+aliena%C3%A7%C3%A3o+fiduci%C3%A1ria.docx/b70e6f2c-5794-c0f3-a7a0-76d547b4e4cc

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoSemValorSemData
Ao(À) Senhor(a)
Diretor da [nome da Instituição Financeira]
Endereço OU Ofício enviado por meio eletrônico
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero
Senhor(a) Diretor(a)
Pelo presente ofício, e atendendo ao contido nos autos supracitados, informo a PENHORA realizada em virtude de decisão nos autos de $!autos.getClasseProcessual().getDescricao() nº $autos.getNumeroUnicoFormatado(), movida por $partesAtivasDocumentos, em face de $partesPassivasDocumentos. A penhora recaiu sobre o veículo abaixo descrito, razão pela qual requisito informações sobre o crédito que o(a)(s) executado(a)(s) detém(êm) sobre o(s) bem(ns), pois o objeto do contrato é de propriedade da instituição financeira e existe alienação fiduciária do veículo. A comunicação a este Juízo deve ser feita no prazo de 30 (trinta) dias para a devida instrução do feito.
Dados do veículo
Renavam: [inserir]
Marca/Modelo: [inserir]
Placa: [inserir]
Ano fabricação/modelo: [inserir]
Cor: [inserir]
Dados do Proprietário
Nome: [inserir]
CPF/CNPJ: [inserir]
Atenciosamente,
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Solicita-se a gentileza de que eventual resposta seja enviada por meio eletrônico para o endereço informado no cabeçalho deste ofício, ou pelo sistema mensageiro/malote digital, caso tenha acesso, com a comprovação do cumprimento da determinação judicial e indicação do número do processo ou número do cumprimento.
```

---

## 08.226 OFÍCIO - INSTITUIÇÃO FINANCEIRA - Solicita informações sobre ativo financeiro bloqueado no SISBAJUD

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894930/08.226+OF%C3%8DCIO+-+INSTITUI%C3%87%C3%83O+FINANCEIRA+-+Solicita+informa%C3%A7%C3%B5es+sobre+ativo+financeiro+bloqueado+no+SISBAJUD.docx/51106670-ce06-c2ee-51b0-3db89e5bfac7

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoSemValorSemData
Ao(À) Senhor(a)
Diretor da [Nome da Instituição Financeira]
[ Endereço físico ***OU*** Ofício enviado por meio eletrônico (xxxxx@xxxx.xxx) ]
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero
Prezado(a) Senhor(a),
Pelo presente ofício, e atendendo ao contido nos autos supracitados, solicito informações sobre o ativo bloqueado, notadamente quanto à sua natureza e forma de liquidação, uma vez que, conforme minuta do SISBAJUD em anexo, o bloqueio incidiu sobre ativos escriturados ou por instituição sem comando para venda, ou, ainda, não precificados.
Atenciosamente,
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Solicita-se a gentileza de que eventual resposta seja enviada por meio eletrônico para o endereço informado no cabeçalho deste ofício, ou pelo sistema mensageiro/malote digital, caso tenha acesso, com a comprovação do cumprimento da determinação judicial e indicação do número do processo ou número do cumprimento.
```

---

## 08.228 OFÍCIO - POLÍCIA MILITAR - Reforço Policial - Diligência Oficial de Justiça (Juiz)

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894930/08.228+OF%C3%8DCIO+-+POL%C3%8DCIA+MILITAR+-+Refor%C3%A7o+Policial+-+Dilig%C3%AAncia+Oficial+de+Justi%C3%A7a+%28Juiz%29.docx/972246ad-bcc3-dfd1-96f8-e0b183cffc7a

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Ao(À) Sr.(a) Comandante
Batalhão da Polícia Militar do Estado do Paraná
[ Endereço físico ***OU*** Ofício enviado por meio eletrônico (xxxxx@xxxx.xxx) ]
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero
Prezado(a) Senhor(a),
Atendendo ao contido nos autos supracitados, solicito as providências necessárias no sentido de disponibilizar reforço policial em auxílio ao(à) Sr(a) Oficial(a) de Justiça responsável pelo cumprimento do MANDADO DE XXXXXX, expedido nos presentes autos.
Menciono também que o endereço onde a ordem deverá ser cumprida é: Rua/Av. XXXXXXXXXXXXXXXX, nº XXXX, Cidade de XXXX.
Atenciosamente,
$assinaturaJuizDireito2
OBSERVAÇÃO: Solicita-se a gentileza de que eventual resposta seja enviada por meio eletrônico para o endereço informado no cabeçalho deste ofício, ou pelo sistema mensageiro/malote digital, caso tenha acesso, com a comprovação do cumprimento da determinação judicial e indicação do número do processo ou número do cumprimento.
```

---

## 08.230.001 OFÍCIO - Requisição de testemunha - Servidor Público

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894930/08.230.001+OF%C3%8DCIO+-+Requisi%C3%A7%C3%A3o+de+testemunha+-+Servidor+P%C3%BAblico.docx/c199f33b-e016-e28a-34a1-9f3c88c67230

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Ao(À) [nome do cargo ou de tratamento, se houver]
[Nome do Órgão Público destinatário]
[ Endereço físico ***OU*** Ofício enviado por meio eletrônico (xxxxx@xxxx.xxx) ]
$cumprimentoCartorio.getTipoCumprimento().getDescricao()
$cumprimentoNumero
Prezado(a) XXXXXX,
Pelo presente ofício, requisito o(a)(s) servidor(es), abaixo indicado(a)(s), lotado(a)(s) no(a) Nome do Órgão Público, a fim de participar(em) da $audienciaTipo designada, na data, hora e forma informadas a seguir, na qualidade de testemunha(s), nos termos do art. 221, § 3º, do Código de Processo Penal.
Testemunha(s)
$parteSelecionadaDadosBasicos
$audienciaTipo
Data e Hora: $audienciaDataHora
Modalidade: $audienciaModalidade
IMPORTANTE:
a) Em caso de audiência na modalidade virtual (telepresencial), caberá ao(à) interessado(a) providenciar a estrutura técnica necessária (celular ou computador com internet), conforme instruções ao final deste documento;
b) Sendo inviável tecnicamente a participação em audiência telepresencial, deve comparecer presencialmente ao endereço informado no início deste documento, na data e hora marcadas, com antecedência mínima de 30 (trinta) minutos, levando um documento de identificação com foto;
c) Se não puder participar da audiência marcada, entre em contato antecipadamente com a Secretaria do Juizado e solicite a remarcação.
Advertências:
a)  Se verificada a ausência da testemunha sem justificativa anterior, esta poderá pagar as despesas do adiamento da audiência, bem como ser expedido mandado de condução coercitiva, para que o(a) Oficial(a) de Justiça lhe traga à audiência, independentemente de sua vontade (art. 455, § 5º, CPC), sem prejuízo de processo penal por crime de desobediência (art. 330 do Código Penal);
b) Caso faça afirmação falsa, negar ou omitir a verdade como testemunha, poderá incorrer no crime de falso testemunho, previsto no art. 342 do Código Penal.
Atenciosamente,
$assinaturaJuizDireito2
OBSERVAÇÃO: Solicita-se a gentileza de que eventual resposta seja enviada por meio eletrônico para o endereço informado no cabeçalho deste ofício, ou pelo sistema mensageiro/malote digital, caso tenha acesso, com a comprovação do cumprimento da determinação judicial e indicação do número do processo ou número do cumprimento.
INSTRUÇÕES PARA PARTICIPAÇÃO DE AUDIÊNCIA NA MODALIDADE VIRTUAL:
[cel] Acesso à sala de Audiência Virtual:
[cel] A audiência virtual será realizada em sala virtual por meio da internet pela plataforma Microsoft Teams. / a) pelo endereço eletrônico https://projudi.tjpr.jus.br/projudi/, opção "Consulta por Chave de Validação", inserindo a "Chave da audiência/identificadora" $audienciaChave / b) por meio de link $audienciaLink / c) por meio de QR Code informado, apontando a câmera do celular para a figura abaixo: / $audienciaQRCode
[cel] Formas de acesso:
[cel] a) celular smartphone: instalar o aplicativo Microsoft Teams (não há necessidade de criação de conta); / b) computador em navegador da internet. / Para mais informações, acesse os vídeos instrutivos nos links https://youtu.be/WnqoRcZ_jHg e https://youtu.be/H9FhN10uuRw
[cel] Orientações para a realização de Audiência Virtual:
[cel] 1) Encontre um local silencioso para participar da audiência; / 2) Esteja com um documento oficial de identificação com foto em mãos (RG, CNH, Passaporte, Carteira de Trabalho), o qual deverá ser apresentado durante a audiência; / 3) Verifique se o celular smartphone ou computador utilizado possui conexão estável à internet e condições adequadas de tráfego de dados para garantia da qualidade de som e imagem; / 4) Verifique se o dispositivo é equipado com câmera e microfone em devido funcionamento; / 5) Entre no link de acesso com antecedência mínima de 15 (quinze) minutos; / 6) Caso necessite que seja apresentado algum documento do processo durante a audiência, solicite ao(à) condutor(a) da audiência seu compartilhamento na tela; / 7) Em caso de depoimento ou interrogatório, a pessoa questionada deverá estar sozinha no ambiente, exceto quando se tratar de menor de idade, o qual deverá estar acompanhado do representante legal.
```

---

## 08.232 OFÍCIO - INSS - Consultas e comunicação de ordens judiciais - Gerência Executiva

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894930/08.232+OF%C3%8DCIO+-+INSS+-+Consultas+e+comunica%C3%A7%C3%A3o+de+ordens+judiciais+-+Ger%C3%AAncia+Executiva.docx/09afc4eb-7398-5c7e-2217-9d64c71b1c9e

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Ao(À) Sr(a) Gerente
Gerência Executiva do INSS de Curitiba (gexctb@inss.gov.br)
Gerência Executiva do INSS de Cascavel (gexcas@inss.gov.br)
Gerência Executiva do INSS de Ponta Grossa (gexpgr@inss.gov.br)
Gerência Executiva do INSS de Maringá (gexmrg@inss.gov.br)
Gerência Executiva do INSS de Londrina (gexlon@inss.gov.br)
Ofício enviado por meio eletrônico
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero
Prezado(a) Senhor(a),
Atendendo ao contido nos autos supracitados, solicito [***escolher uma das solicitações abaixo***]
(i) informação sobre histórico de empréstimo consignado (não disponível no sistema Prevjud do INSS) em nome de: $parteSelecionadaDadosBasicos
(ii) a suspensão de desconto de parcela de empréstimo consignado implementado pela instituição financeira XXX, sob contrato nº XXX, em nome de: $parteSelecionadaDadosBasicos
(iii) a penhora de créditos em benefício previdenciário conforme dados abaixo:
Beneficiário(a) devedor(a): $parteSelecionadaDadosBasicos
Valor Total da Penhora: R$ XXX,XX (valor por extenso)
Duração: X parcelas mensais e consecutivas, sendo X parcelas no valor de R$ XXX,XX (valor por extenso) e a última no valor de R$ XXX,XX (valor por extenso)
Titular do crédito: $sugestaoPartesProcessoAtiva
O desconto deverá ser iniciado a partir da primeira remuneração após o protocolo deste ofício, e os valores deverão ser depositados em conta judicial vinculada a estes autos e Juízo, a ser aberta no momento da primeira transferência, na agência nº XXX da Caixa Econômica Federal.
Solicito, por fim, que encaminhe a este Juízo o comprovante de implementação da penhora, bem como comprovante dos depósitos judiciais realizados, em se tratando de penhora destinada a crédito referente a pensão alimentícia, a autoridade responsável fica ciente de que pratica crime contra a administração da Justiça, bem como incide nas penas do art. 22 da Lei de Alimentos nº 5.478/1968, aquele que, de qualquer modo, ajuda o devedor a se eximir do pagamento de pensão alimentícia judicialmente fixada, ou se recusa a executar ordem de desconto em folha de pagamento ou, ainda, a procrastina.
(iv) implantação/alteração/exclusão de pensão alimentícia aplicada mensalmente sobre benefício previdenciário ou assistencial, conforme dados abaixo:
Beneficiário(a) devedor(a): $parteSelecionadaDadosBasicos
Valor Mensal: R$ XXX,XX (valor por extenso), equivalente a XX% (xxx por cento) do proveito mensal recebido, respeitados os descontos obrigatórios (INSS e IR)
Titular do crédito: $sugestaoPartesProcessoAtiva
Conta de destino: nº XXX, agência XXX, Banco XXX, conta de titularidade do(a) representante legal Sr(a). Nome do Representante Legal (CPF nº XXXXXXX) do(a) beneficiário(a) da pensão alimentícia.
Ainda, seguem anexos os seguintes documentos solicitados: (i) certidão de nascimento, documento de identidade e CPF do(a) titular se menor de 16 anos, e CPF, comprovante de endereço e endereço eletrônico de e-mail do(a) representante legal, nomeados como “NOME DO CIDADÃO_Nº CPF DO CIDADÃO_ORIGINAIS.pdf” e “NOME DO CIDADÃO_Nº CPF DO CIDADÃO_TERCEIROS.pdf”, respectivamente; (ii) CPF, comprovante de endereço e endereço eletrônico de e-mail do(a) titular se maior de 16 anos, nomeados como “NOME DO CIDADÃO_Nº CPF DO CIDADÃO_SIMPLES.pdf”.
Solicito, por fim, que encaminhe a este Juízo o comprovante da implementação da pensão alimentícia, bem como comprovante dos depósitos judiciais realizados, em se tratando de penhora destinada a crédito referente a pensão alimentícia, a autoridade responsável fica ciente de que pratica crime contra a administração da Justiça, bem como incide nas penas do art. 22 da Lei de Alimentos nº 5.478/1968, aquele que, de qualquer modo, ajuda o devedor a se eximir do pagamento de pensão alimentícia judicialmente fixada ou se recusa a executar ordem de desconto em folha de pagamento ou, ainda, a procrastina.
(v) cadastramento/alteração/exclusão de representante legal em benefício previdenciário ou assistencial
conforme dados abaixo:
Excluir: Sr(a). Nome do Representante Legal (CPF nº XXXXXXX)
Incluir: Sr(a). Nome do Representante Legal (CPF nº XXXXXXX)
Cadastrar: Sr(a). Nome do Representante Legal (CPF nº XXXXXXX)
Ainda, seguem anexos os seguintes documentos solicitados: documento de representação, documento de identificação do representante e comprovante de endereço.
(vi) emissão de declaração de inexistência de dependentes (não disponível no sistema Prevjud do INSS) em nome de: $parteSelecionadaDadosBasicos
(vii) informação sobre xxxxx para instrução processual (não disponível no sistema Prevjud do INSS) em nome de: $parteSelecionadaDadosBasicos
Atenciosamente,
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Solicita-se a gentileza de que eventual resposta seja enviada por meio eletrônico para o endereço informado no cabeçalho deste ofício, ou pelo sistema mensageiro/malote digital, caso tenha acesso, com a comprovação do cumprimento da determinação judicial e indicação do número do processo ou número do cumprimento.
```

---

## 08.234 OFÍCIO - JUÍZO DEPRECADO - Solicita informações de CP física

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894930/08.234+OF%C3%8DCIO+-+JU%C3%8DZO+DEPRECADO+-+Solicita+informa%C3%A7%C3%B5es+de+CP+f%C3%ADsica.docx/1de4b937-1c1e-bb7c-e56c-98b0edf63321

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Ao(À) Sr.(a) Escrivão(ã) ou Chefe de Secretaria
XXXª Vara XXX da Comarca de XXXX
Ofício enviado por meio eletrônico
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero
Prezado(a) Senhor(a),
Atendendo ao contido nos autos supracitados, solicito as providências necessárias no sentido de prestar informações acerca do cumprimento da Carta Precatória distribuída sob nº XXXXXXXXXXXXXXXX.
Atenciosamente,
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Solicita-se a gentileza de que eventual resposta seja enviada por meio eletrônico para o endereço informado no cabeçalho deste ofício, ou pelo sistema mensageiro/malote digital, caso tenha acesso, com a comprovação do cumprimento da determinação judicial e indicação do número do processo ou número do cumprimento.
```

---

## 08.236 OFÍCIO - Reiteração

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894930/08.236+OF%C3%8DCIO+-+Reitera%C3%A7%C3%A3o.docx/223a387f-bff3-b253-0114-a74e61ce1776

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Ao(À) Sr.(a) Diretor(a)
NOME DA INSTITUIÇÃO
[ Endereço físico ***OU*** Ofício enviado por meio eletrônico (xxxxx@xxxx.xxx) ]
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero
Prezado(a) Senhor(a),
Atendendo ao contido nos autos supracitados, reitero o Ofício nº XXXX, tendo em vista que até a presente data não se obteve resposta, sob pena de comunicação à Corregedoria-Geral da Justiça / crime de desobediência.
Tudo em conformidade com as cópias que instruem o presente ofício.
Atenciosamente,
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Solicita-se a gentileza de que eventual resposta seja enviada por meio eletrônico para o endereço informado no cabeçalho deste ofício, ou pelo sistema mensageiro/malote digital, caso tenha acesso, com a comprovação do cumprimento da determinação judicial e indicação do número do processo ou número do cumprimento.
```

---

## 08.242.002 OFÍCIO - EMPREGADOR - Penhora em folha - Alimentos

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894930/08.242.002+OF%C3%8DCIO+-+EMPREGADOR+-+Penhora+em+folha+-+Alimentos.docx/07af8426-5618-9f00-22eb-7176909c2ca1

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
Ao(À) [nome do cargo ou de tratamento, se houver]
[Nome do Departamento, Entidade, Setor destinatário]
[ Endereço físico ***OU*** Ofício enviado por meio eletrônico (xxxxx@xxxx.xxx) ]
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero
Prezado(a) Senhor(a),
Atendendo ao contido nos autos supracitados, solicito que, sobre os rendimentos líquidos do executado $partePoloPassivoCompleto (valor bruto, descontados os valores referentes a imposto de renda e contribuição previdenciária), seja descontado o valor de R$ XXXXX (valor por extenso), até que seja integralmente quitado o crédito do exequente no valor de R$ XXXXXX (valor por extenso).
Os valores descontados devem ser depositados na conta XXXXX, agência XXX, Banco XXX, de titularidade de XXXXX, CPF XXXX.
Para mais informações e envio de comprovantes, entrar em contato pelos dados do cabeçalho.
Desde já, resta ciente de que o descumprimento do presente ofício poderá acarretar a imputação do crime de desobediência, além da possibilidade de imposição de multa diária.
Atenciosamente,
$assinaturaUsuarioLogadoPorOrdemJuiz2
OBSERVAÇÃO: Solicita-se a gentileza de que eventual resposta seja enviada por meio eletrônico para o endereço informado no cabeçalho deste ofício, ou pelo sistema mensageiro/malote digital, caso tenha acesso, com a comprovação do cumprimento da determinação judicial e indicação do número do processo ou número do cumprimento.
```

---

## 08.243 OFÍCIO - JUÍZO DEPRECANTE - Devolução de Carta Precatória (CP)

*Marcação no quadro: Novo*

Arquivo: https://gesprijud.tjpr.jus.br/documents/d/gesprijud/08-243-oficio-juizo-deprecante-devolucao-de-carta-precatoria-cp-

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoSemValorSemData
Ao(À) Sr.(a) Escrivão(ã) ou Chefe de Secretaria
XXº Juizado XXXX da Comarca de XXXX
Ofício enviado eletronicamente
$cumprimentoCartorio.getTipoCumprimentoCartorio().getDescricao()
$cumprimentoNumero
Prezado(a) Senhor(a),
Pelo presente ofício, comunico a devolução da Carta Precatória distribuída sob nº XXXXXXXXXXXXXXXX, em razão de que [***ESCOLHER DENTRE AS OPÇÕES ABAIXO***]
[i] foi devidamente cumprida.
[ii] a(s) diligência(s) deprecada(s) retornou(aram) negativa(s).
[iii] houve ausência de resposta ao(s) expediente(s) encaminhado(s) por este juízo deprecado após decurso do prazo assinalado.
[iv] foi comunicada a extinção do processo principal.
[v] houve pedido/determinação de devolução.
[vi] não foram recolhidas as respectivas custas.
[vii] não foi cumprido o art. 260 do CPC.
Seguem anexados os documentos relacionados à presente deprecata.
Atenciosamente,
$assinaturaUsuarioLogadoPorOrdemJuiz2
(Assinatura autorizada pelo Decreto Judiciário nº 753/2011)
OBSERVAÇÃO: Solicita-se a gentileza de que eventual resposta seja enviada por meio eletrônico para o endereço informado no cabeçalho deste ofício, ou pelo sistema mensageiro/malote digital, caso tenha acesso, com a comprovação do cumprimento da determinação judicial e indicação do número do processo ou número do cumprimento.
```
