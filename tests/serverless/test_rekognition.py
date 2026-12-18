from unittest.mock import MagicMock

from src.serverless.services.rekognition import detect_label

def test_detect_label(monkeypatch):
    monkeypatch.setenv("MAX_LABELS", "10")
    monkeypatch.setenv("MIN_CONFIDENCE", "80")

    mock_client = MagicMock()
    mock_client.detect_labels.return_value = {
        "Labels": [
            {
                "Name": "Hello", 
                "Confidence": 90
            }
        ]
    }
    actual_result = detect_label("test-bucket", "hello.png", mock_client)

    mock_client.detect_labels.assert_called_once_with(
        Image = {
            "S3Object": {
                "Bucket": "test-bucket",
                "Name": "hello.png"
            }
        },
        MaxLabels = 10,
        MinConfidence = 80
    )
    assert actual_result["Labels"][0]["Name"] == "Hello"
