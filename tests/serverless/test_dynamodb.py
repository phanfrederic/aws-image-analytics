from __future__ import annotations

import datetime
import decimal
from typing import TYPE_CHECKING

import boto3
import pytest
from moto import mock_aws
if TYPE_CHECKING:
    from types_boto3_dynamodb.service_resource import Table

from src.serverless.services.dynamodb import put_item

@pytest.fixture
def dynamodb_table():
    with mock_aws():
        dynamodb_client = boto3.resource("dynamodb", region_name="eu-west-3")
        yield dynamodb_client.create_table(
            AttributeDefinitions=[
                {
                    "AttributeName": "ObjectKey", 
                    "AttributeType": "S"
                }
            ],
            BillingMode="PAY_PER_REQUEST",
            KeySchema=[
                {
                    "AttributeName": "ObjectKey", 
                    "KeyType": "HASH"
                }
            ],
            TableName="test-table"
        ) 

def test_put_item(dynamodb_table: Table) -> None:
    label_list = [
        {
            "LabelName": "Hello", 
            "LabelConfidence": decimal.Decimal("100.00")
        },
        {
            "LabelName": "World", 
            "LabelConfidence": decimal.Decimal("97.18")
        }
    ]
    object_key = "folder/hello world.jpg"

    put_item(dynamodb_table, label_list, object_key)
    item_attribute = dynamodb_table.get_item(
        Key={
           "ObjectKey": object_key 
        }
    )
    item = item_attribute["Item"]

    assert item["ImageLabel"] == label_list
    assert item["ObjectKey"] == object_key
    datetime.datetime.fromisoformat(item["UploadTime"])
    assert 1 == 10
