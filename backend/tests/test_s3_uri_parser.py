import pytest

from app.data.sources.s3_storage import parse_s3_uri


def test_parse_s3_uri_success() -> None:
    ref = parse_s3_uri("s3://bucket-name/path/to/file.zip")
    assert ref.bucket == "bucket-name"
    assert ref.key == "path/to/file.zip"


@pytest.mark.parametrize(
    "uri",
    [
        "http://bucket/path",
        "s3://bucket-only",
        "s3:///missing-bucket",
    ],
)
def test_parse_s3_uri_invalid(uri: str) -> None:
    with pytest.raises(ValueError):
        parse_s3_uri(uri)
