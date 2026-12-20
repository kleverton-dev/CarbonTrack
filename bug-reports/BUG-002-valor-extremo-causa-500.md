# BUG-002: Consumo extremamente alto causa erro 500 e corrompe a listagem

**Gravidade:** Alta
**Status:** Corrigido
**Endpoint:** POST /activities, GET /activities

## Resumo
Enviar um valor de consumo muito grande (1e308) faz a API retornar 500 e
gravar no banco um registro com emissões infinitas. Depois disso, a listagem
de atividades também passa a retornar 500 para todos os usuários.

## Passos para reproduzir
1. Enviar POST /activities com o corpo:
   {"category": "fuel", "consumption": 1e308}
2. Observar a resposta.
3. Enviar GET /activities.

## Resultado esperado
- Passo 2: status 422 (entrada recusada).
- Passo 3: status 200 com a lista de atividades.

## Resultado obtido
- Passo 2: status 500.
- Passo 3: status 500 (o registro estragado fica no banco).

## Causa
O cálculo consumption x fator resulta em infinito. O banco aceita o valor,
mas ele não pode ser convertido para JSON, o que quebra qualquer resposta
que o inclua.

## Correção
- Limite máximo de consumo (1.000.000) e rejeição de NaN/Infinity no schema.
- Tratamento do erro 422 para não repetir o valor recebido na resposta
  (repetir NaN/Infinity quebrava o JSON e gerava um 500).

## Testes de regressão
- tests/api/test_boundaries.py::test_huge_consumption_is_rejected_with_422
- tests/api/test_boundaries.py::test_huge_consumption_does_not_break_the_list
- tests/api/test_boundaries.py::test_nan_and_infinity_are_rejected_with_422
- tests/api/test_boundaries.py::test_limit_value_is_accepted

## Observação
O limite de 1.000.000 é uma decisão provisória. Precisa ser confirmada
como regra de negócio.