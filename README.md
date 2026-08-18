# Checkpoint 1 - AWS Lambda

Projeto acadêmico com AWS Lambda em Python.

## Estrutura

```
checkpoint1/
├── lambda_function.py
└── README.md
```

## Deploy

```bash
zip function.zip lambda_function.py

aws lambda create-function \
  --function-name checkpoint1 \
  --runtime python3.12 \
  --role arn:aws:iam::<account-id>:role/<role-name> \
  --handler lambda_function.lambda_handler \
  --zip-file fileb://function.zip
```

## Teste

```bash
aws lambda invoke \
  --function-name checkpoint1 \
  output.json && cat output.json
```
