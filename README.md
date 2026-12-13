# monitor-licitacoes
Bot de Monitoramento de Licitações PNCP

Por padrão, o bot monitora licitações geológicas cuja unidade de contratação seja em **Minas Gerais (MG)**.

## Filtros

- `UF_FILTRO`: siglas separadas por vírgula. Exemplo: `MG,SP`. Para desativar o filtro geográfico, use `UF_FILTRO=`.
- `MUNICIPIOS_FILTRO`: municípios separados por vírgula. Exemplo: `Belo Horizonte,Contagem`.
- `DIAS_A_FRENTE`: horizonte de propostas abertas, em dias. Padrão: `60`.
- `MAX_PAGINAS`: máximo de páginas consultadas por execução. Padrão: `400`.
- `MAX_ALERTAS`: máximo de alertas enviados por execução. Padrão: `80`.

## Instalação

```bash
pip install -r requirements.txt
python main.py
```
