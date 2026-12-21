# CarbonTrack QA Lab

![Testes](https://github.com/kleverton-dev/CarbonTrack/actions/workflows/tests.yml/badge.svg)

API para registrar atividades que emitem carbono (energia, combustível e
transporte), construída para **praticar e demonstrar Quality Assurance (QA)**:
testes automatizados, relatórios de bug, testes de regressão e integração
contínua.

O foco do projeto não é só a API, e sim como garantir que ela funciona.

## Tecnologias

Python 3.14, FastAPI, SQLAlchemy, SQLite, Pytest, Httpx e GitHub Actions.

## Endpoints

| Método | Rota | O que faz |
| :--- | :--- | :--- |
| POST | `/activities` | Registra uma atividade e calcula as emissões |
| GET | `/activities` | Lista as atividades |
| GET | `/activities/{id}` | Busca uma atividade pelo id |
| DELETE | `/activities/{id}` | Remove uma atividade |

Categorias aceitas: `energy`, `fuel` e `transport`.
O consumo deve ser maior que 0 e no máximo 1.000.000 (limite provisório).

## Como rodar

```bash
python -m venv .venv
source .venv/bin/activate        # no fish: source .venv/bin/activate.fish
pip install -r requirements.txt
uvicorn backend.main:app --reload
```

Depois abra http://127.0.0.1:8000/docs para ver a documentação interativa.

## Como rodar os testes

```bash
pytest -v
```

Os testes não precisam do servidor ligado: cada teste usa um banco
temporário e isolado, então não mexem nos seus dados.

## Estratégia de testes

- **Testes de API** com Pytest: criação, consulta, exclusão e validações.
- **Testes de valor-limite**: o último valor aceito (1.000.000) e o primeiro
  recusado (1.000.001), além de valores extremos como `1e308`, `NaN` e `Infinity`.
- **Testes de regressão**: cada bug corrigido ganhou um teste que impede
  que ele volte.
- **Isolamento**: banco temporário por teste.
- **CI**: os testes rodam automaticamente a cada push (GitHub Actions).

O plano de testes está em [`test-cases/`](test-cases/).

## Bugs encontrados

| ID | Problema | Status |
| :--- | :--- | :--- |
| [BUG-001](bug-reports/) | Campo `unit` aparecia no POST mas não no GET | Corrigido |
| [BUG-002](bug-reports/) | Consumo muito alto causava erro 500 e quebrava a listagem | Corrigido |

## Estrutura

```
backend/       código da API
tests/api/     testes automatizados
test-cases/    plano de testes e casos
bug-reports/   relatórios de bugs
.github/       configuração do CI
```

## Próximos passos

- Endpoint de resumo de emissões
- Frontend simples
- Testes de tela com Playwright
- Teste de consulta SQL comparando banco e API

## Sobre o projeto

Projeto de estudo feito por Kleverton para praticar QA de ponta a ponta.