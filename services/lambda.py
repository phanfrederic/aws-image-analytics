import decimal
import json

import dynamodb
import event_helper
import rekognition

def handler(event: dict, _context: any) -> dict:
    item_failure_list = []

    for sqs_record in event.get("Records", []):
        try:
            s3_event = json.loads(sqs_record["body"])
            for s3_record in s3_event.get("Records", []):
                bucket_name, object_key = event_helper.extract_record(s3_record)
                rekognition_response = rekognition.detect_label(bucket_name, object_key)
                label_list = event_helper.format_label(rekognition_response)
                dynamodb.put_item(label_list, object_key)

        except Exception as e :
            item_failure_list.append(
                {
                    "itemIdentifier": sqs_record["messageId"]
                }
            )
            print(e)

    return {"batchItemFailures": item_failure_list}
