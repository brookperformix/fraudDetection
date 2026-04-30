from __future__ import annotations

from dataclasses import dataclass

import boto3
from botocore.client import BaseClient

from app.core.config import settings


@dataclass(frozen=True)
class S3ObjectRef:
    bucket: str
    key: str


def build_s3_client() -> BaseClient:
    if not settings.aws_access_key_id or not settings.aws_secret_access_key:
        raise ValueError("AWS_ACCESS_KEY_ID and AWS_SECRET_ACCESS_KEY are required for S3 access.")
    if not settings.aws_s3_bucket_name:
        raise ValueError("AWS_S3_BUCKET_NAME is required for S3 access.")

    return boto3.client(
        "s3",
        aws_access_key_id=settings.aws_access_key_id,
        aws_secret_access_key=settings.aws_secret_access_key,
        region_name=settings.aws_default_region,
        endpoint_url=settings.aws_endpoint_url or None,
    )


def upload_bytes(*, key: str, payload: bytes, content_type: str = "application/zip") -> S3ObjectRef:
    client = build_s3_client()
    client.put_object(
        Bucket=settings.aws_s3_bucket_name,
        Key=key,
        Body=payload,
        ContentType=content_type,
    )
    return S3ObjectRef(bucket=settings.aws_s3_bucket_name, key=key)


def download_bytes(*, bucket: str, key: str) -> bytes:
    client = build_s3_client()
    response = client.get_object(Bucket=bucket, Key=key)
    body = response["Body"].read()
    return body if isinstance(body, bytes) else bytes(body)


def parse_s3_uri(uri: str) -> S3ObjectRef:
    if not uri.startswith("s3://"):
        raise ValueError(f"Invalid S3 URI: {uri}")

    remainder = uri[len("s3://") :]
    bucket, sep, key = remainder.partition("/")
    if not sep or not bucket or not key:
        raise ValueError(f"Invalid S3 URI: {uri}")
    return S3ObjectRef(bucket=bucket, key=key)
