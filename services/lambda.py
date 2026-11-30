import boto3
import datetime
import decimal
import json
import os
import urllib

dynamodb_client = boto3.resource("dynamodb")
dynamodb_table = dynamodb_client.Table(os.environ["TABLE_NAME"])
rekognition_client = boto3.client("rekognition")

def handler(event, context):
  item_failure_list = []

  for sqs_record in event.get("Records", []):
    try:
      s3_event = json.loads(sqs_record["body"])

      for s3_record in s3_event.get("Records", []):
        bucket_name = s3_record["s3"]["bucket"]["name"]
        object_key = urllib.parse.unquote_plus(s3_record["s3"]["object"]["key"])

        rekognition_response = rekognition_client.detect_labels(
          Image = {
            "S3Object": {
              "Bucket": bucket_name,
              "Name": object_key
            }
          },
          MaxLabels = int(os.environ["MAX_LABELS"]),
          MinConfidence = int(os.environ["MIN_CONFIDENCE"])
        )

        label_list = [
          {
            "LabelName": label["Name"], 
            "LabelConfidence": decimal.Decimal(str(round(label["Confidence"], 2)))
          } 
          for label in rekognition_response["Labels"]
        ]

        dynamodb_table.put_item(
          Item = {
            "ObjectKey": object_key,
            "UploadTime": datetime.datetime.now(datetime.UTC).isoformat(),
            "ImageLabel": label_list
          }
        )

    except Exception as e : 
      item_failure_list.append(
        {
          "itemIdentifier": sqs_record["messageId"]
        }
      )
      print(e)
  
  return {"batchItemFailures": item_failure_list}