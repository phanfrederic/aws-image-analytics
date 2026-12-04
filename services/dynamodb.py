import datetime
import os

import boto3

dynamodb_client = boto3.resource("dynamodb")
dynamodb_table = dynamodb_client.Table(os.environ["TABLE_NAME"])

def put_item(label_list: list, object_key: str) -> None:
    dynamodb_table.put_item(
        Item = {
            "ImageLabel": label_list,
            "ObjectKey": object_key,
            "UploadTime": datetime.datetime.now(datetime.UTC).isoformat()
        }
    )
