import json
import os
import traceback

import boto3

import src.serverless.services.dynamodb as dynamodb
import src.serverless.services.event_helper as event_helper
import src.serverless.services.rekognition as rekognition

dynamodb_client = boto3.resource("dynamodb")
dynamodb_table = dynamodb_client.Table(os.environ["TABLE_NAME"])
rekognition_client = boto3.client("rekognition")

def handler(event: dict, _context: any) -> dict:
    failure_list = []

    for sqs_record in event.get("Records", []):
        try:
            s3_event = json.loads(sqs_record.get("body", {}))
            for s3_record in s3_event.get("Records", []):
                bucket_name, object_key = event_helper.extract_record(s3_record)
                rekognition_response = rekognition.detect_label(bucket_name, object_key,
                                                                rekognition_client)
                label_list = event_helper.format_label(rekognition_response)
                dynamodb.put_item(dynamodb_table, label_list, object_key)

        except:
            exception_detail = (
                "An error has occured while handling S3 object "
                f"in Lambda function : {traceback.format_exc()}"
            )
            print(exception_detail.replace("\n", "\r"))
            failure_list.append(
                {
                    "itemIdentifier": sqs_record["messageId"]
                }
            )

    return {
        "batchItemFailures": failure_list
    }
