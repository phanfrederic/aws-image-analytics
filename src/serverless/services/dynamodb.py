from __future__ import annotations

import datetime
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from types_boto3_dynamodb.service_resource import Table

def put_item(dynamodb_table: Table, label_list: list, object_key: str) -> None:
    print(f"Adding '{object_key}' item to '{dynamodb_table.table_name}' table")
    dynamodb_table.put_item(
        Item={
            "ImageLabel": label_list,
            "ObjectKey": object_key,
            "UploadTime": datetime.datetime.now(datetime.UTC).isoformat()
        }
    )
