import json
import boto3
import os
from boto3.dynamodb.conditions import Attr

dynamodb = boto3.resource("dynamodb")
TABELA = dynamodb.Table(os.environ.get("TABELA_OFERTAS"))

def lambda_handler(event, context):
    params = event.get("queryStringParameters") or {}

    filtro_marca = params.get("marca")
    filtro_cidade = params.get("cidade")

    scan_kwargs = {}

    filtro = None

    if filtro_marca:
        filtro = Attr("marca_normalizada").eq(filtro_marca.lower())

    if filtro_cidade:
        cond = Attr("cidade").eq(filtro_cidade)
        filtro = cond if filtro is None else filtro & cond

    if filtro:
        scan_kwargs["FilterExpression"] = filtro

    response = TABELA.scan(**scan_kwargs)

    return {
        "statusCode": 200,
        "body": json.dumps(response.get("Items", []), ensure_ascii=False)
    }
