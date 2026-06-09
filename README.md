# Currency Monitor

Script de linha de comando em Python para consulta de cotações em tempo real de Dólar Americano, Euro e Bitcoin em relação ao Real Brasileiro. Consome a AwesomeAPI e exibe um painel consolidado no terminal com indicador de variação diária.

Desenvolvido exclusivamente com a biblioteca padrão do Python (`urllib.request`, `json`, `datetime`) — sem dependências externas.

---

## Funcionalidades Principais

- Consulta simultânea de USD, EUR e BTC via endpoint único da AwesomeAPI
- Exibe preço de compra (`bid`), máxima e mínima do dia (`high`/`low`)
- Calcula alerta de variação com base no campo `pctChange`: classifica a cotação como ALTA, QUEDA ou ESTÁVEL conforme limiar configurável
- Exibe data e hora local da consulta no cabeçalho do painel
- Em caso de falha de rede ou resposta malformada, encerra com mensagem de erro legível — sem stack trace exposto

---

## Pré-requisitos e Dependências

- Python 3.10 ou superior
- Nenhuma dependência de terceiros — stdlib exclusivamente
- Conexão à internet ativa no momento da execução

Verificação da versão instalada:

```bash
python --version
```

---

## Instalação

```bash
git clone https://github.com/Sunny4pollo/currency-monitor.git
cd currency-monitor
```

Nenhuma etapa adicional de configuração é necessária.

---

## Uso

```bash
python monitor_cotacoes.py
```

O script não aceita argumentos — a consulta é sempre executada para os três pares de moeda configurados (USD-BRL, EUR-BRL, BTC-BRL).

---

## Saída esperada

```
Buscando cotações... OK

==============================================================
  MONITOR DE COTAÇÕES          Consulta: 09/06/2026 14:32:10
==============================================================
  MOEDA                              COMPRA   ALERTA
--------------------------------------------------------------
  Dólar Americano        R$     5,7318   ESTÁVEL (+0.08%)
  Euro                   R$     6,2541   ALTA  (+1.34%)
  Bitcoin                R$  358.420,00   QUEDA (-2.17%)
--------------------------------------------------------------
  Máx/Mín do dia:
  Dólar Americano        H: R$     5,7612  L: R$     5,6990
  Euro                   H: R$     6,3100  L: R$     6,1850
  Bitcoin                H: R$  365.000,00  L: R$  351.200,00
==============================================================
```

---

## Configuração

O limiar de alerta (padrão: `1.0%`) é controlado pela constante `ALERT_THRESHOLD` no topo do arquivo:

```python
ALERT_THRESHOLD = 1.0
```

Para adicionar novas moedas, inclua o par desejado em `CURRENCY_KEYS` e ajuste a URL `API_URL` conforme a [documentação da AwesomeAPI](https://docs.awesomeapi.com.br/api-de-moedas):

```python
CURRENCY_KEYS = {
    "USDBRL": "Dólar Americano",
    "EURBRL": "Euro",
    "BTCBRL": "Bitcoin",
    "JPYBRL": "Iene Japonês",  # exemplo de extensão
}

API_URL = "https://economia.awesomeapi.com.br/json/last/USD-BRL,EUR-BRL,BTC-BRL,JPY-BRL"
```

---

## Estrutura do repositório

```
currency-monitor/
├── monitor_cotacoes.py
└── README.md
```

---

## Limitações conhecidas

- A API não exige autenticação, mas pode impor rate limiting em consultas muito frequentes em ambiente de produção; para uso pontual via CLI, não há restrição documentada
- O campo `create_date` retornado pela API está em UTC-3; o script exibe o horário local da máquina no momento da execução, o que pode divergir marginalmente do horário da cotação
- Testado em Windows 10/11 e Ubuntu 22.04 com Python 3.10 e 3.12

---

## Fonte de dados

[AwesomeAPI — API de Cotações](https://docs.awesomeapi.com.br/api-de-moedas) — API pública brasileira, sem necessidade de cadastro ou chave de acesso.

---

## Autor

[Sunn](https://github.com/seu-usuario) — Análise e Desenvolvimento de Sistemas, PUCPR
