# 06. Adjudicação — modelos GESPRIJUD (Juizado Especial Cível)

- Tipo de cumprimento (PROJUDI): Auto de Adjudicação, Carta de Adjudicação
- Tipo de documento: Carta de Adjudicação
- Fonte: https://gesprijud.tjpr.jus.br/quadros-de-modelos-projudi-juizados (coleta em 30/12/2026)
- Texto extraído dos arquivos .docx de consulta. `[cel]` marca conteúdo de célula de tabela; ` / ` separa parágrafos dentro da célula.
- A expedição real deve usar o modelo de mesmo nome no PROJUDI, que pode estar mais atualizado.

---

## 06.206 CARTA DE ADJUDICAÇÃO

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894924/06.206+CARTA+DE+ADJUDICA%C3%87%C3%83O.docx/5e0c43ff-ad20-8c2c-92c0-602167f7a8ca

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
CARTA DE ADJUDICAÇÃO / ALIENAÇÃO / ARREMATAÇÃO
$cumprimentoNumero
O(A) Doutor(a) $vara.getJuizTitular().getNome(), Juiz(a) de Direito do $!autos.getJuizResponsavel().getNome(), da $vara.getDescricao(), Estado do Paraná, que assina este documento eletronicamente,
FAZ SABER a todos que tiverem o conhecimento deste documento que, perante este Juízo, processou-se a demanda acima indicada com a inteira observância das prescrições legais, na qual foi(ram) adjudicado(s) / alienado(s) / arrematado(s) ao(à)(s) $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaDadosBasicos, o(s) bem(ns) descrito(s) abaixo:
BEM(NS) ADJUDICADO(S) / ALIENADO(S) / ARREMATADO(S): ***inserir descrição dos bens imóveis, veículos automotores ou outros bens dependentes de registro no órgão competente***
Para tal, deve ser registrada a adjudicação / alienação / arrematação e cancelado o registro da penhora que originou a execução.
Ainda, em cumprimento ao disposto nos art. 877, 880 e 901 do Código de Processo Civil c/c art. 515, inc. I, do Código de Normas do Foro Extrajudicial do TJPR (Provimento nº 249/2013), instruem esta Carta de Adjudicação / Alienação / Arrematação os seguintes documentos:
1) Auto de Adjudicação / Termo de Alienação / Auto de Arrematação (seq. XX);
2) Quitação do imposto de transmissão (seq. XX);
3) Demais documentos necessários (seq. XX).
4) ...
Considerando o procedimento de remessa dos autos via Sistema Projudi, conforme determinado pela Instrução Normativa Conjunta nº 136/2023-GCJ/GC, os anexos mencionados acima poderão ser consultados pelo(a) Oficial, Tabelião(ã), Notário(a) ou Registrador(a) diretamente no processo.
Eu, $logon.getNome(), $logon.getGrupo().getDescricao(), conferi e digitei.
$assinaturaJuizDireito2
(assinado eletronicamente)
```

---

## 06.207 AUTO DE ADJUDICAÇÃO

Arquivo: https://gesprijud.tjpr.jus.br/documents/52127994/69894924/06.207+AUTO+DE+ADJUDICA%C3%87%C3%83O.docx/2bedfde6-9685-3080-2a4b-c0b371fd99e4

```text
$formatacaoModeloPadrao
$cabecalho
$dadosProcessoCompletoSemContato
AUTO DE ADJUDICAÇÃO
$cumprimentoNumero
Em cumprimento ao determinado nos autos acima descritos pelo(a) Juiz(a) de Direito $!autos.getJuizResponsavel().getNome(), do $vara.getDescricao(), houve a adjudicação do bem penhorado pela parte $!parteSelecionada.tipoParteProcesso.descricao $parteSelecionadaNome nos seguintes termos:
BEM(NS): [descrever o bem]
AVALIAÇÃO: R$ XXX,XX (valor por extenso)
ADJUDICANTE: $parteSelecionadaDadosBasicos
Eu, $logon.getNome(), $logon.getGrupo().getDescricao(), digitei e conferi.
$assinaturaJuizDireito2
(assinado eletronicamente)
```
