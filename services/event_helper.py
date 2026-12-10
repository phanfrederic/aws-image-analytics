import decimal
import urllib

def extract_record(s3_record: dict) -> tuple:
    print("Extracting bucket name and object key from S3 record")
    bucket_name = s3_record["s3"]["bucket"]["name"]
    object_key = urllib.parse.unquote_plus(s3_record["s3"]["object"]["key"])
    return bucket_name, object_key

def format_label(rekognition_response: dict) -> list:
    print("Formatting label(s) of Rekognition response")
    a=1/0
    return [
        {
            "LabelName": label["Name"], 
            "LabelConfidence": decimal.Decimal(str(round(label["Confidence"], 2)))
        }
        for label in rekognition_response["Labels"]
    ]
