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
                    {"Name": "Hello", "Confidence": 99.997},
                    {"Name": "World", "Confidence": 97.177}
                ]
            }, 
            [
                {"LabelName": "Hello", "LabelConfidence": decimal.Decimal("100.00")},
                {"LabelName": "World", "LabelConfidence": decimal.Decimal("97.18")}
            ]
        ),
        (
            {"Labels": []},
            []
        )
    ]
)
def test_format_label(test_input: dict, expected_result: list) -> None:
    actual_result = services.event_helper.format_label(test_input)
    assert actual_result == expected_result
    assert all(isinstance(result["LabelConfidence"], decimal.Decimal) for result in actual_result)
