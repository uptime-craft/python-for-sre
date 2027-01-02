import boto3

s3 = boto3.client("s3")
bucket = "uptimecraft-demo-bucket"

# Upload a small object into the bucket
s3.put_object(
    Bucket=bucket,
    Key="hello.txt",
    Body=b"Uptimecraft test file"
)

# List objects in the bucket
response = s3.list_objects_v2(Bucket=bucket)

objects = response.get("Contents", [])

if not objects:
    print(f"Bucket '{bucket}' is empty")
else:
    print(f"Objects in '{bucket}':")
    for obj in objects:
        print(f"- {obj['Key']} ({obj['Size']} bytes)")