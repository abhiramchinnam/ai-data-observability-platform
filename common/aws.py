from __future__ import annotations
import boto3
from common.config import env
def session():
    return boto3.session.Session(region_name=env("AWS_REGION", "us-east-1"))
def s3_client(): return session().client("s3")
def sns_client(): return session().client("sns")
def athena_client(): return session().client("athena")
