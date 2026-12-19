# Plano de Testes — CarbonTrack QA Lab

## 1. Objetivo
Validar o cálculo de emissões, a persistência e o tratamento de erros da API CarbonTrack (`http://127.0.0.1:8000`) antes de avançar para o frontend e a automação.

## 2. Escopo
- **Em escopo:** `POST /activities`, `GET /activities`, `GET /activities/{activity_id}`, `DELETE /activities/{activity_id}` e regras de validação de `category` e `consumption`.
- **Fora de escopo (nesta etapa):** `GET /dashboard/summary`, `POST /calculate`, suíte E2E com Playwright e pipeline CI/CD.

## 3. Ambiente de testes
- **API:** FastAPI servida via Uvicorn em `127.0.0.1:8000` (Swagger `/docs`).
- **Execução:** testes manuais via interface Swagger no navegador.

## 4. Riscos e observações de contrato
- **Divergência de schema:** `POST /activities` retorna `unit: "kgCO2e"`, enquanto `GET /activities/{id}` omite esse campo.
- **Formatação numérica:** `emissions` retornou inteiro (`5`) para `consumption: 100` em vez de decimal (`5.0`).
- **Documentação OpenAPI:** respostas `404` em `GET` e `DELETE` aparecem como `Undocumented` no Swagger.

## 5. Critérios de aprovação
- Cenários válidos retornam `200`/`201` com cálculo coerente.
- Entradas inválidas (`consumption <= 0`, categoria fora de `energy`/`fuel`/`transport`) retornam `422`.
- IDs inexistentes retornam `404` com mensagem padronizada.

## 6. Evidências iniciais
- `POST /activities` (`energy`, `100`) -> `201` (`id: 5`, `emissions: 5`, `unit: "kgCO2e"`).
- `GET /activities/5` -> `200` (sem `unit`).
- `GET /activities/9999` -> `404` (`Activity not found`).
- `POST /activities` (`energy`, `-10`) -> `422` (`Input should be greater than 0`).
- `POST /activities` (`invalida`, `100`) -> `422` (`Input should be 'energy', 'fuel' or 'transport'`).
- `POST /activities` (`energy`, `0`) -> `422` (`Input should be greater than 0`, `gt: 0`).
- `DELETE /activities/9999` -> `404` (`Activity not found`).
