from __future__ import annotations

import os
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from types_boto3_rekognition.client import RekognitionClient

def detect_label(bucket_name: str, object_key: str, rekognition_client: RekognitionClient) -> dict:
    print(f"Detecting object(s) within '{object_key}' image in '{bucket_name}' bucket")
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
