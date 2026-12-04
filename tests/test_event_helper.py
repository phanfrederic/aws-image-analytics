import pytest

import services.event_helper

@pytest.mark.parametrize(
    "test_input, expected_result", [
        ("folder/hello.jpg", "folder/hello.jpg"),
        ("folder/hello+world.jpg", "folder/hello world.jpg")
    ]
)
def test_extract_record(test_input: str, expected_result: str) -> None:
    s3_record = {
        "s3": {
            "bucket": {
               "name": "test-bucket"
            },
            "object": {
               "key": test_input,
            }
         }
      }

    assert services.event_helper.extract_record(s3_record) == ("test-bucket", expected_result)

@pytest
def test_format_label() -> None:
    rekognition_label = {
        "Labels": [
            {
                "Name": "Mobile",
                "Confidence": 99.997
            },
            {
                "Name": "Cell",
                "Confidence": 97.177
            }
        ]
    }

    assert services.event_helper.format_label(rekognition_label) == [
        {
            "LabelName": "Mobile", 
            "LabelConfidence": 99.997
        },
        {
            "LabelName": "Cell", 
            "LabelConfidence": 97.177
        }
    ]
