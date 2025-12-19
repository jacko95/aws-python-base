import boto3
import os

s3 = boto3.client("s3")
# s3 = boto3.client(
#     "s3",
#     region_name="eu-central-1",
#     aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
#     aws_secret_access_key=os.getenv("AWS_SECRET_KEY"),
# )

bucket_name = "test-bucket"

# s3.create_bucket(Bucket=bucket_name, CreateBucketConfiguration={'LocationConstraint': 'eu-central-1'})
# print("bucket is created")

file_name = "immagine.png"

# s3.upload_file(file_name, bucket_name, file_name)
# print("File is uploaded")

# s3.download_file(bucket_name, file_name, "downloaded-image.png")
# print('file downloaded')

# response = s3.list_objects_v2(Bucket = bucket_name)
# if "Contents" in response:
#     for obj in response ['Contents']:
#         print(obj["Key"])

s3.delete_object(Bucket=bucket_name, Key=file_name)
print('file deleted')