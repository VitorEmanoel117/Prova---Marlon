import json
import boto3
import os
import uuid

sqs = boto3.client("sqs")

QUEUE_URL = os.environ.get("QUEUE_OFERTAS")

def lambda_handler(event, context):
    # Suporte tanto para API Gateway HTTP API quanto REST API
    body = event.get("body")
    if isinstance(body, str):
        body = json.loads(body)

    oferta_id = str(uuid.uuid4())

    mensagem = {
        "oferta_id": oferta_id,
        "usuario": body.get("usuario"),
        "modelo": body.get("modelo"),
        "marca": body.get("marca"),
        "descricao": body.get("descricao"),
        "cidade": body.get("cidade")
    }

    # Envia para fila
    sqs.send_message(
        QueueUrl=QUEUE_URL,
        MessageBody=json.dumps(mensagem)
    )

    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": "Oferta recebida e enviada para processamento.",
            "oferta_id": oferta_id
        })
    }
