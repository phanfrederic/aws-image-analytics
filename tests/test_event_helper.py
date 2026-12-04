import pytest

import services.event_helper

@pytest.mark.parametrize(
    "test_input, expected_result", [
        ("folder/hello.jpg", "folder/hello.jpg"),
        ("folder/hello+world.jpg", "folder/hellow world.jpg")
    ]
)
def test_extract_record(test_input: str, expected_result: str) -> None:
    record = {
        "s3": {
            "bucket": {
               "name": "test-bucket"
            },
            "object": {
               "key": test_input,
            }
         }
      }

    assert services.event_helper.extract_record(record) == ("test-bucket", expected_result)
