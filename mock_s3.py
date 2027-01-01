import boto3

# boto3 picks up endpoint + credentials from env vars
# (points to local AWS Emulator, not real AWS)
s3 = boto3.client("s3")

# Create a bucket
s3.create_bucket(Bucket="uptimecraft-demo-bucket")
s3.create_bucket(Bucket="second-s3-bucket")


# List all buckets
response = s3.list_buckets()

print("S3 buckets:")
for bucket in response["Buckets"]:
    print(f"- {bucket['Name']}")