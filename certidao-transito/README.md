# Certidão de Trânsito em Julgado (Python)

Expede a certidão de trânsito em julgado de sentença, acórdão ou decisão
(processo penal e execução penal), contando os prazos recursais pelo CPP.
Gera **TXT**, **HTML** (pronto para imprimir em A4) e **DOCX** (se houver `python-docx`).

## Uso

```bash
python3 certidao_transito.py --modelo dados.json   # cria o JSON-modelo
# edite dados.json com os dados do processo
python3 certidao_transito.py dados.json --memoria --saida certidoes/
```

Opções: `--memoria` anexa a memória de cálculo; `--sem-docx`; `--nome` define o nome dos arquivos.
Requer Python 3.10+. DOCX opcional: `pip install python-docx`.

## Campos principais do JSON

| Campo | Descrição |
|---|---|
| `processo` | `numero`, `classe`, `autor`, `reu`, `vara` |
| `decisao` | `tipo` (sentença, acórdão, decisão), `data`, `movimento` |
| `recurso_cabivel` | `apelacao` (5), `apelacao_jecrim` (10), `rese` (5), `agravo_execucao` (5), `embargos_declaracao` (2), `embargos_infringentes` (10), `agravo_regimental` (5), `recurso_especial` (15), `recurso_extraordinario` (15) |
| `urgente` | `true` = réu preso/urgência: **não** aplica a suspensão de 20/12 a 20/01 (art. 798-A CPP) |
| `criterio_data_transito` | `dia_seguinte` (padrão) ou `ultimo_dia` do prazo |
| `polos[]` | `nome` (ex.: "o Ministério Público", "a defesa") e `intimacoes[]`, ou `data_transito_informada` |
| `calendario` | `feriados_locais[]` e `suspensoes[]` (portarias, indisponibilidade do sistema) |
| `local`, `data_emissao`, `assinatura` | fecho da certidão |

Cada intimação: `destinatario`, `tipo` e as datas correspondentes:

- `pessoal` / `mandado` / `audiencia` / `vista` → `data`
- `eletronica` → `data_disponibilizacao` e, se houver, `data_consulta` (sem leitura: ciência tácita em 10 dias)
- `dje` → `data_disponibilizacao` (publicação no 1º dia útil seguinte)
- `edital` → `data_publicacao` e `prazo_edital_dias` (padrão 90)

Opcionais: `recurso`, `prazo_dias`, `prazo_em_dobro` (Defensoria), `data_renuncia`,
`recurso_interposto` (bloqueia a certidão para o polo).

## Regras aplicadas

Art. 798, §§1º e 3º, e art. 798-A do CPP; Súmulas 310, 700 e 710 do STF;
art. 392 do CPP (réu e defensor); Lei 11.419/2006, arts. 4º e 5º; LC 80/94 (prazo em dobro).
Feriados nacionais (fixos e móveis) são calculados automaticamente; feriados
locais e suspensões do Tribunal devem ser informados no JSON.

> A certidão é minuta: confira a memória de cálculo antes de assinar.
