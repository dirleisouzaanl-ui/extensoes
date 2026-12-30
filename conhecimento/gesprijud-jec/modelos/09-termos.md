# 09. Termos — modelos GESPRIJUD (Juizado Especial Cível)

- Tipo de cumprimento (PROJUDI): Termo, Termo de Caução, Termo de Compromisso, Termo de Levantamento de Penhora, Termo de Penhora
- Tipo de documento: Termo
- Fonte: https://gesprijud.tjpr.jus.br/quadros-de-modelos-projudi-juizados (coleta em 30/12/2026)
- Texto extraído dos arquivos .docx de consulta. `[cel]` marca conteúdo de célula de tabela; ` / ` separa parágrafos dentro da célula.
- A expedição real deve usar o modelo de mesmo nome no PROJUDI, que pode estar mais atualizado.

---

## TEMPLATE TEMPLATE - TERMO - JECÍVEL

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894933/TEMPLATE+-+TERMO.docx/8f5e0b63-36f9-8b3b-b88a-e3edbb5758d8

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
TERMO DE XXX
$cumprimentoNumero
No dia $data.getDataPorExtenso(), nesta Secretaria do $vara.getDescricao(), Estado do Paraná, em cumprimento à decisão proferida pelo(a) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome() nestes autos, [ INSERIR TEXTO ] Eu, $logon.getNome(), $logon.getGrupo().getDescricao(), digitei e conferi.
$assinaturaUsuarioLogadoPorOrdemJuiz2
```

---

## 09.202 TERMO - Compromisso de Oficial Ad-Hoc

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894933/09.202+TERMO+-+Compromisso+de+Oficial+Ad-Hoc.docx/5dd03df2-64ec-45e6-a365-e292483b6484

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
TERMO DE COMPROMISSO DE OFICIAL DE JUSTIÇA AD-HOC
$cumprimentoNumero
No dia $data.getDataPorExtenso(), nesta Secretaria do $vara.getDescricao(), Estado do Paraná, onde se encontrava o(a) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome() e eu, servidor(a) $logon.getNome(), apresentou-se o(a) senhor(a) XXXXXX, portador(a) do RG XXXX e CPF XXXX, residente no endereço XXXX, a fim de prestar compromisso como OFICIAL DE JUSTIÇA AD-HOC para a prática apenas dos atos determinados nos autos, sujeitando-se às penas da Lei. Para fins de registro, lavrou-se o presente termo que, após lido e consentido, foi assinado. Eu, $logon.getNome(), $logon.getGrupo().getDescricao(), digitei e conferi.
$assinaturaJuizDireito2
(assinado eletronicamente)
OU
$assinaturaUsuarioLogadoPorOrdemJuiz2
_______________________________________________
XXXXXX
Oficial de Justiça Ad-Hoc
```

---

## 09.203 TERMO - Entrega

*Marcação no quadro: Novo*

Arquivo: https://gesprijud.tjpr.jus.br/documents/d/gesprijud/09-203-termo-entrega

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
TERMO DE ENTREGA
$cumprimentoNumero
No dia $data.getDataPorExtenso(), nesta Secretaria do $vara.getDescricao(), Estado do Paraná, em cumprimento à decisão proferida pelo(a) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome() nos presentes autos, apresentou-se o(a) senhor(a) $parteSelecionadaDocumentos, a fim de EFETUAR A RETIRADA DE XXXXXXX nos autos acima descritos, sujeitando-se às penas da Lei. Para fins de registro, lavrou-se o presente termo que, após lido e consentido, foi assinado. Eu, $logon.getNome(), $logon.getGrupo().getDescricao(), digitei e conferi.
$assinaturaUsuarioLogadoPorOrdemJuiz2
_____________________________________
$parteSelecionadaNome
Recebedor(a)
```

---

## 09.207 TERMO - Retificação

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894933/09.207+TERMO+-+Retifica%C3%A7%C3%A3o.docx/be7d61ae-ebb7-86cf-0d47-c66e1efec610

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
TERMO DE RETIFICAÇÃO
$cumprimentoNumero
No dia $data.getDataPorExtenso(), nesta Secretaria do $vara.getDescricao(), Estado do Paraná, em cumprimento à decisão proferida pelo(a) Juiz(íza) de Direito $!autos.getJuizResponsavel().getNome() nos presentes autos, apresentou-se o(a) senhor(a) $parteSelecionadaDadosBasicos para que se procedesse à RETIFICAÇÃO DE XXXXXXX, sujeitando-se às penas da Lei. Para fins de registro, lavrou-se o presente termo que, após lido e consentido, foi assinado. Eu, $logon.getNome(), $logon.getGrupo().getDescricao(), digitei e conferi.
$assinaturaUsuarioLogadoPorOrdemJuiz2
_________________________________
$parteSelecionadaNome
Retificante
```

---

## 09.210 TERMO - Caução - Depósito de valores

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894933/09.210+TERMO+-+Cau%C3%A7%C3%A3o+-+Dep%C3%B3sito+de+valores.docx/690134b5-1f1d-60be-8fb3-54e323ebc131

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
TERMO DE CAUÇÃO
$cumprimentoNumero
No dia $data.getDataPorExtenso() e em cumprimento ao determinado nos autos em epígrafe pelo(a) Juiz(íza) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), lavro o presente TERMO DE CAUÇÃO, a fim de garantir [***INSERIR MOTIVO DA CAUÇÃO***], por meio dos valores depositados pelo(a) senhor(a) $parteSelecionadaDocumentos, em conta judicial junto à Caixa Econômica Federal, operação 040, conta XXXX-X, no valor de R$ XXX,XX (valor em extenso), de acordo com comprovante de depósito juntado no mov. XX dos autos. Eu, $logon.getNome(), $logon.getGrupo().getDescricao(), digitei e conferi.
$assinaturaUsuarioLogadoPorOrdemJuiz2
_______________________________
$parteSelecionadaNome
$!parteSelecionada.tipoParteProcesso.descricao
Depositante
```

---

## 09.215 TERMO - Penhora - Rosto dos autos

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894933/09.215+TERMO+-+Penhora+-+Rosto+dos+autos.docx/73643e0d-f437-a261-c0b6-a82d9d077ec5

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
TERMO DE PENHORA NO ROSTO DOS AUTOS
$cumprimentoNumero
No dia $data.getDataPorExtenso(), nesta Secretaria do $vara.getDescricao(), Estado do Paraná, em cumprimento ao determinado nos autos em epígrafe pelo(a) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome() nos autos acima descritos, lavrei o presente TERMO DE PENHORA decretada sobre crédito existente nos presentes autos, por decisão proferida pelo(a) Juiz(a) de Direito XXXX nos autos de XXXXXXX, nº XXXXXXXX-XX.XXXX.X.XX, em trâmite na XXª Vara Xxx da Comarca de XXX , em que consta como credor XXXXXXX, no valor de R$ X.XXX,XX (valor por extenso), atualizado até XX/XX/20XX, nos presentes autos. Eu, $logon.getNome(), $logon.getGrupo().getDescricao(), digitei e conferi.
$assinaturaUsuarioLogadoPorOrdemJuiz2
```

---

## 09.216 TERMO - Arresto - Veículo

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894933/09.216+TERMO+-+Arresto+-+Ve%C3%ADculo.docx/863bb3b8-2374-2165-6a3f-150fdda7cac8

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
TERMO DE ARRESTO DE VEÍCULO
$cumprimentoNumero
No dia $data.getDataPorExtenso(), nesta Secretaria do $vara.getDescricao(), Estado do Paraná, em cumprimento ao determinado nos autos em epígrafe pelo(a) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), lavrei o presente TERMO DE ARRESTO sobre o veículo abaixo descrito e de propriedade do(a) $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos. O valor da dívida é de R$ XXX,XX (valor em extenso), atualizado até XX/XX/20XX.
Dados do veículo
Renavam: [inserir]
Marca/Modelo: [inserir]
Placa: [inserir]
Ano fabricação/modelo: [inserir]
Cor: [inserir]
Eu, $logon.getNome(), $logon.getGrupo().getDescricao(), digitei e conferi.
$assinaturaUsuarioLogadoPorOrdemJuiz2
```

---

## 09.217 TERMO - Penhora - Veículo

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894933/09.217+TERMO+-+Penhora+-+Ve%C3%ADculo.docx/6eb5147d-9ea4-50c5-3031-8ac6462b3aea

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
TERMO DE PENHORA SOBRE VEÍCULO
$cumprimentoNumero
No dia $data.getDataPorExtenso(), nesta Secretaria da $vara.getDescricao(), Estado do Paraná, em cumprimento ao determinado nos autos em epígrafe pelo(a) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), lavrei o presente TERMO DE PENHORA sobre o veículo abaixo descrito e de propriedade do(a) $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos, ficando este(a) como depositário do bem. O valor da dívida é de R$ XXX,XX (valor em extenso), atualizado até XX/XX/20XX.
Dados do veículo
Renavam: [inserir]
Marca/Modelo: [inserir]
Placa: [inserir]
Ano fabricação/modelo: [inserir]
Cor: [inserir]
A avaliação do veículo automotor segue o valor previsto na tabela de preço médio de veículos no mercado nacional da Fundação Instituto de Pesquisas Econômicas (FIPE) (art. 871, inc. IV, CPC), consultada na data de XX/XX/20XX e com cópia em anexo, sendo no valor de R$ XX.XXX,XX (valor por extenso).
Eu, $logon.getNome(), $logon.getGrupo().getDescricao(), digitei e conferi.
$assinaturaUsuarioLogadoPorOrdemJuiz2
```

---

## 09.218 TERMO - Arresto - Veículo alienado

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894933/09.218+TERMO+-+Arresto+-+Ve%C3%ADculo+alienado.docx/d39fc67e-2eac-ae01-60c7-2e02353119d5

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
TERMO DE ARRESTO DE VEÍCULO
$cumprimentoNumero
No dia $data.getDataPorExtenso(), e em cumprimento ao determinado nos autos em epígrafe pelo(a) Juiz(íza) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), lavrei o presente TERMO DE ARRESTO do veículo, para garantia dos direitos sobre o veículo alienado fiduciariamente abaixo descrito, que o(a)  $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos possui. O valor da dívida é de R$ XXX,XX (valor em extenso), atualizado até XX/XX/20XX.
Dados do veículo
Renavam: [inserir]
Marca/Modelo: [inserir]
Placa: [inserir]
Ano fabricação/modelo: [inserir]
Cor: [inserir]
Credor fiduciário: [inserir]
Eu, $logon.getNome(), $logon.getGrupo().getDescricao(), digitei e conferi.
$assinaturaUsuarioLogadoPorOrdemJuiz2
```

---

## 09.219 TERMO - Penhora dos direitos - Veículo alienado

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894933/09.219+TERMO+-+Penhora+dos+direitos+-+Ve%C3%ADculo+alienado.docx/e7969cfe-590a-9693-0a2a-be624db250c7

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
TERMO DE PENHORA DE DIREITOS SOBRE VEÍCULO
$cumprimentoNumero
Em $data.getDataPorExtenso(), nesta Secretaria do $vara.getDescricao(), Estado do Paraná, em cumprimento ao determinado nos autos em epígrafe pelo(a) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), lavrei o presente TERMO DE PENHORA sobre os direitos sobre o veículo alienado fiduciariamente abaixo descrito, que o(a) $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos possui, ficando este(a) como depositário do bem. O valor da dívida é de R$ XXX,XX (valor por extenso), atualizado até XX/XX/20XX.
Dados do veículo
Renavam: [inserir]
Marca/Modelo: [inserir]
Placa: [inserir]
Ano fabricação/modelo: [inserir]
Cor: [inserir]
Credor fiduciário: [inserir]
A avaliação do veículo automotor segue o valor previsto na tabela de preço médio de veículos no mercado nacional da Fundação Instituto de Pesquisas Econômicas (FIPE) (art. 871, inc. IV, CPC), consultada na data de XX/XX/20XX e com cópia em anexo, sendo no valor de R$ XX.XXX,XX (valor por extenso).
Eu, $logon.getNome(), $logon.getGrupo().getDescricao(), digitei e conferi.
$assinaturaUsuarioLogadoPorOrdemJuiz2
```

---

## 09.220 TERMO - Levantamento de penhora - Veículo

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894933/09.220+TERMO+-+Levantamento+de+penhora+-+Ve%C3%ADculo.docx/254aaadd-73e6-429c-18b6-fb174e3285d6

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
TERMO DE LEVANTAMENTO DE PENHORA SOBRE VEÍCULO
$cumprimentoNumero
No dia $data.getDataPorExtenso(), e em cumprimento ao determinado nos autos em epígrafe pelo(a) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), lavrei o presente TERMO DE LEVANTAMENTO DE PENHORA sobre o veículo / os direitos sobre o veículo alienado fiduciariamente abaixo descrito, que o(a) senhor(a) $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos possui.
Dados do veículo
Renavam: [inserir]
Marca/Modelo: [inserir]
Placa: [inserir]
Ano fabricação/modelo: [inserir]
Cor: [inserir]
Credor fiduciário: [inserir]
Eu, $logon.getNome(), $logon.getGrupo().getDescricao(), digitei e conferi.
$assinaturaUsuarioLogadoPorOrdemJuiz2
```

---

## 09.221 TERMO - Penhora - Bem Imóvel

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894933/09.221+TERMO+-+Penhora+-+Bem+Im%C3%B3vel.docx/d44e20da-5421-32f8-d98c-fe478c9eeaf2

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
TERMO DE PENHORA SOBRE IMÓVEL
$cumprimentoNumero
No dia $data.getDataPorExtenso(), nesta Secretaria do $vara.getDescricao(), Estado do Paraná, em cumprimento ao determinado pelo(a) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome() nos autos acima descritos, lavrei o presente TERMO DE PENHORA sobre o imóvel de matrícula nº XXXXXX, registrado ao Xº Serviço de Registro de Imóveis da Comarca de XXXXXXX, e de propriedade do(a) $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos, ficando este(a) como depositário do bem. Eu, $logon.getNome(), $logon.getGrupo().getDescricao(), digitei e conferi.
$assinaturaUsuarioLogadoPorOrdemJuiz2
```

---

## 09.222 TERMO - Levantamento de penhora - Bem Imóvel

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894933/09.222+TERMO+-+Levantamento+de+penhora+-+Bem+Im%C3%B3vel.docx/1ff2a09f-78cf-0d9e-8462-31dd8259b1d5

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
TERMO DE LEVANTAMENTO DE PENHORA SOBRE IMÓVEL
$cumprimentoNumero
No dia $data.getDataPorExtenso(), e em cumprimento ao determinado nos autos em epígrafe pelo(a) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), lavrei o presente TERMO DE LEVANTAMENTO DE PENHORA sobre imóvel de matrícula nº XXXXXX, registrado no Xº Serviço de Registro de Imóveis da Comarca de XXXXXXX, e de propriedade do(a) senhor(a) $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos. Eu, $logon.getNome(), $logon.getGrupo().getDescricao(), digitei e conferi.
$assinaturaUsuarioLogadoPorOrdemJuiz2
```

---

## 09.234 TERMO - Compromisso de Depositário Fiel

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894933/09.234+TERMO+DE+COMPROMISSO+-+Deposit%C3%A1rio+Fiel.docx/87766902-9d11-1229-bed8-49832245aa0b

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
TERMO DE COMPROMISSO
DEPOSITÁRIO FIEL
$cumprimentoNumero
No dia $data.getDataPorExtenso(), e em cumprimento ao determinado pelo(a) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), foi elaborado o presente termo de compromisso no qual foi nomeado(a) [**preencher com nome do depositário**] como FIEL DEPOSITÁRIO(A) do(s) bem(ns) abaixo descritos, aceitando esta função e assumindo integral responsabilidade pela guarda e zelo do bem.
BEM(NS): [**preencher a IDENTIFICAÇÃO COMPLETA DO(S) BEM(NS)**]
Eu, $logon.getNome(), $logon.getGrupo().getDescricao(), digitei e conferi.
$assinaturaUsuarioLogadoPorOrdemJuiz2
_________________________________________
NOME DO DEPOSITÁRIO(A)
Depositário(a)
```

---

## 09.235 TERMO - OUTRO JUÍZO - Penhora no rosto dos autos

*Marcação no quadro: Novo*

Arquivo: https://gesprijud.tjpr.jus.br/documents/d/gesprijud/09-235-termo-outro-juizo-penhora-no-rosto-dos-autos

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
TERMO DE PENHORA NO ROSTO DOS AUTOS
$cumprimentoNumero
No dia $data.getDataPorExtenso(), nesta Secretaria do(a) $vara.getDescricao(), Estado do Paraná, em cumprimento ao determinado nos autos em epígrafe pelo(a) Juiz(íza) de Direito $!autos.getJuizResponsavel().getNome(), lavrei o presente TERMO DE PENHORA decretada sobre crédito existente em nome do(a) executado(a) $parteSelecionadaDadosBasicos, nos autos de XXXXXXX, nº XXXXXXXX-XX.XXXX.X.XX, em trâmite na XXª Vara Xxx da Comarca de XXX, no valor de R$ XXX,XX (valor por extenso), atualizado até XX/XX/20XX.
Eu, $logon.getNome(), $logon.getGrupo().getDescricao(), digitei e conferi.
$assinaturaUsuarioLogadoPorOrdemJuiz2
```
