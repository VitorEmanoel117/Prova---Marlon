import json
import boto3
import os
from datetime import datetime

dynamodb = boto3.resource("dynamodb")
TABELA = dynamodb.Table(os.environ.get("TABELA_OFERTAS"))

def lambda_handler(event, context):
    for record in event["Records"]:
        msg = json.loads(record["body"])

        # Normalização simples
        msg["marca_normalizada"] = msg["marca"].strip().lower()
        msg["modelo_normalizado"] = msg["modelo"].strip().lower()
        msg["criado_em"] = datetime.utcnow().isoformat()

        # Persistência
        TABELA.put_item(Item=msg)

    return {
        "statusCode": 200,
        "body": "Mensagens processadas."
    }
