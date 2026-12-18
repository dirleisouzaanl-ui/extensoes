---
name: verifica-preparo
description: Verifica o preparo do Recurso Inominado no JEC (TJPR) e escolhe o modelo da certidão — A (pessoa privada, guia paga e comprovada em 48 h), B (sem guia, AJG pedida na petição do recurso) ou C (ente público, isento pelo art. 1.007, § 1º, CPC) — com guia, data do pagamento, valor e pontos de atenção. Etapa 4 da certidao-preparo.
---

# Verifica o preparo

```bash
python3 -I scripts/preparo.py lt.json rc.json      # saídas das etapas 1 e 2
```

## Regras

- **C**: União, Estado, Município, autarquia, fundação pública (INSS, DETRAN, Prefeitura…) → isento, REGULAR.
  Sociedade de economia mista e empresa pública exploradora de atividade econômica (Banco do Brasil, CEF) **não**
  são isentas: Modelo A.
- **Guia do recorrente**, nesta ordem: nº citado na petição → última guia vinculada entre a decisão e o recurso →
  1ª guia vinculada depois do recurso (ex.: vinculada pela Secretaria). Cada guia serve a um recurso só, e a guia
  citada nos documentos de um recurso fica reservada a ele (outro recurso não a toma por proximidade).
- **Aditamento**: 2ª petição da mesma parte vai na mesma certidão. Petição que se declara aditamento de recurso que
  não está no dossiê (dossiê parcial) não gera certidão: pede o dossiê a partir da sentença.
- **B**: nenhuma guia e pedido de AJG na petição do recurso → "pendente de análise pelo Juízo", sem REGULAR/IRREGULAR.
  AJG já decidida: ponto de atenção.
- **A — REGULAR** quando o pagamento e a comprovação (anexo do recurso ou informação de pagamento no PROJUDI)
  ocorrem até 2 dias após a interposição. Caiu no 2º dia: conferir hora a hora (48 h corridas, art. 42, § 1º).
- Data do pagamento diferente no PROJUDI e no comprovante: a certidão usa a do PROJUDI e o ponto de atenção diz se
  as duas cabem nas 48 h.
- **IRREGULAR**: sem guia nem AJG; pagamento ou comprovação após 48 h; valor recolhido menor que a guia
  (FONAJE 80: não há complementação).
- Sempre lembrar de conferir se a guia inclui as custas de 1º grau (art. 54, parágrafo único).
