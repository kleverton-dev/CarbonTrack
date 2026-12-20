# BUG-001: Campo "unit" aparece no POST mas não aparece no GET

**Gravidade:** Baixa
**Status:** Aberto
**Endpoint:** POST /activities e GET /activities/{id}

## Resumo
Ao criar uma atividade, a API devolve o campo "unit" (kgCO2e). Ao buscar
a mesma atividade pelo id, o campo "unit" não vem na resposta.

## Passos para reproduzir
1. Enviar POST /activities com {"category": "energy", "consumption": 100}.
2. Anotar o id que veio na resposta.
3. Enviar GET /activities/{id} usando esse id.

## Resultado esperado
As duas respostas têm os mesmos campos, incluindo "unit".

## Resultado obtido
- POST devolve: id, category, consumption, emissions e unit.
- GET devolve: id, category, consumption e emissions (sem unit).

## Por que isso é um problema
Quem for usar a API vai receber dados diferentes dependendo de qual endpoint chamou, e o frontend pode mostrar a unidade e deixar branco em outro.