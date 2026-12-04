import datetime
import os

import boto3

dynamodb_client = boto3.resource("dynamodb")
dynamodb_table = dynamodb_client.Table(os.environ["TABLE_NAME"])

def put_item(object_key: str, label_list: list) -> None:
    dynamodb_table.put_item(
        Item = {
            "ObjectKey": object_key,
            "UploadTime": datetime.datetime.now(datetime.UTC).isoformat(),
            "ImageLabel": label_list
        }
    )