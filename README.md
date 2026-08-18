# Checkpoint 1 - AWS Lambda

Projeto acadêmico desenvolvido para a disciplina **Serverless Computing e Arquiteturas Event-Driven**.

A aplicação utiliza uma função **AWS Lambda** desenvolvida em Python e disponibilizada por meio de uma **Function URL**.

## Provedor

* **AWS**
* **AWS Lambda**
* **Região:** `us-east-1`
* **Runtime:** Python 3.12

## Estrutura do projeto

```text
checkpoint1/
├── lambda_function.py
├── test_lambda.py
└── README.md
```

## Descrição

A função Lambda implementa três comportamentos HTTP:

* `GET /` — rota principal da aplicação.
* `GET /health` — verificação de saúde da função.
* Qualquer outra rota — retorna HTTP `404 Not Found`.

A função foi implantada na AWS Lambda e disponibilizada por meio de uma Function URL.

## Como executar os testes localmente

### Pré-requisitos

* Python 3.12 ou superior.
* AWS CLI configurado, caso seja necessário realizar operações na AWS.

### Executar os testes

Na raiz do projeto, execute:

```bash
python3 test_lambda.py
```

Os testes verificam o comportamento das rotas implementadas pela função.

## Rotas

### GET `/`

Retorna HTTP `200` com:

```json
{
  "message": "Checkpoint 1 - OK",
  "status": "success"
}
```

### GET `/health`

Retorna HTTP `200` com:

```json
{
  "status": "ok"
}
```

### GET `/rota-inexistente`

Rotas que não estão implementadas retornam HTTP `404` com:

```text
Not Found
```

## Deploy na AWS

Para empacotar o código da função:

```bash
zip function.zip lambda_function.py
```

Para atualizar o código da função Lambda:

```bash
aws lambda update-function-code \
  --function-name checkpoint1 \
  --zip-file fileb://function.zip \
  --region us-east-1
```

## Teste via AWS CLI

A função também pode ser testada diretamente utilizando a AWS CLI:

```bash
aws lambda invoke \
  --function-name checkpoint1 \
  --region us-east-1 \
  --payload '{"httpMethod":"GET","path":"/"}' \
  output.json

cat output.json
```

## Resultado esperado

A função foi testada após o deploy e apresentou os seguintes resultados:

| Método | Rota                | Status HTTP |
| ------ | ------------------- | ----------: |
| GET    | `/`                 |         200 |
| GET    | `/health`           |         200 |
| GET    | `/rota-inexistente` |         404 |

## Observação sobre a entrega

A **Function URL pública não é disponibilizada neste README**, pois o repositório do projeto é público.

Conforme orientação da disciplina, a URL da função ativa deve ser informada **exclusivamente no campo de comentários/caixa de texto da entrega no Canvas**, permitindo que o professor realize os testes de avaliação.

## Autor

Projeto desenvolvido para fins acadêmicos.
