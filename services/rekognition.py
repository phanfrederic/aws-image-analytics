import os

import boto3

rekognition_client = boto3.client("rekognition")

def detect_label(bucket_name: str, object_key: str) -> dict:
    return rekognition_client.detect_labels(
        Image = {
            "S3Object": {
                "Bucket": bucket_name,
                "Name": object_key
            }
        },
        MaxLabels = int(os.environ["MAX_LABELS"]),
        MinConfidence = int(os.environ["MIN_CONFIDENCE"])
    )
