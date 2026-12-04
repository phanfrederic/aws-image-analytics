import decimal
import json
import urllib

import dynamodb
import rekognition

def handler(event: dict, _context: any) -> dict:
    item_failure_list = []

    for sqs_record in event.get("Records", []):
        try:
            s3_event = json.loads(sqs_record["body"])

            for s3_record in s3_event.get("Records", []):
                bucket_name = s3_record["s3"]["bucket"]["name"]
                object_key = urllib.parse.unquote_plus(s3_record["s3"]["object"]["key"])

                rekognition_response = rekognition.detect_label(bucket_name, object_key)
                label_list = [
                    {
                        "LabelName": label["Name"], 
                        "LabelConfidence": decimal.Decimal(str(round(label["Confidence"], 2)))
                    }
                    for label in rekognition_response["Labels"]
                ]

                dynamodb.put_item(label_list, object_key)

        except Exception as e :
            item_failure_list.append(
                {
                    "itemIdentifier": sqs_record["messageId"]
                }
            )
            print(e)

    return {"batchItemFailures": item_failure_list}
