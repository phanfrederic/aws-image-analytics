import decimal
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

@pytest.mark.parametrize(
    "test_input, expected_result", [
        (
            {
                "Labels": [
                    {"Name": "Mobile", "Confidence": 99.997},
                    {"Name": "Cell", "Confidence": 97.177}
                ]
            }, 
            [
                {"LabelName": "Mobile", "LabelConfidence": decimal.Decimal("100.00")},
                {"LabelName": "Cell", "LabelConfidence": decimal.Decimal("97.18")}
            ]
        ),
        (
            {"Labels": []},
            []
        )
    ]
)
def test_format_label(test_input: dict, expected_result: list) -> None:
    assert services.event_helper.format_label(test_input) == expected_result
    assert all(isinstance(result["LabelConfidence"], decimal.Decimal) for result in expected_result)
