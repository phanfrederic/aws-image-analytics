from unittest.mock import MagicMock

from services.rekognition import detect_label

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

    result = detect_label("test-bucket", "hello.png", mock_client)
    assert result["Labels"][0]["Name"] == "Hello"