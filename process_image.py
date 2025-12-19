import os
import uuid
import boto3
from dotenv import load_dotenv

load_dotenv()

rekognition = boto3.client(
    "rekognition",
    region_name="eu-central-1",
    aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
    aws_secret_access_key=os.getenv("AWS_SECRET_KEY"),
)

s3 = boto3.client(
    "s3",
    region_name="eu-central-1",
    aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
    aws_secret_access_key=os.getenv("AWS_SECRET_KEY"),
)


def process_image(file_path):

    print("FILE:", file_path)

    with open(file_path, "rb") as f:
        file_bytes = f.read()

    filename = os.path.basename(file_path)
    ext = filename.split(".")[-1]

    rekognition_params = {
        "Image": {"Bytes": file_bytes}
    }

    detect_labels = rekognition.detect_moderation_labels(**rekognition_params)
    moderation_labels = detect_labels.get("ModerationLabels", [])

    print("Risultato Rekognition:", detect_labels)

    if len(moderation_labels) > 0:
        print("L'immagine contiene contenuti sensibili / pornografici")
        print("Etichette:", moderation_labels)
        return {
            "status": "blocked",
            "reason": "contenuti sensibili",
            "labels": moderation_labels
        }

    print("\nL'immagine è accettabile.")

    # UPLOAD SU S3
    key = f"images/booking_post/{uuid.uuid4()}.{ext}"

    print("Upload su S3:")
    print("Bucket:", os.getenv("AWS_BUCKET_NAME"))
    print("Key:", key)

    try:
        s3.put_object(
            Bucket=os.getenv("AWS_BUCKET_NAME"),
            Key=key,
            Body=file_bytes
        )

        s3_url = f"https://{os.getenv('AWS_BUCKET_NAME')}.s3.amazonaws.com/{key}"
        print("Upload completato:", s3_url)

    except Exception as e:
        print("Errore upload:", e)
        return {"status": "error", "message": str(e)}

    return {
        "status": "success",
        "s3_location": s3_url,
        "s3_key": key,
    }

if __name__ == "__main__":
    result = process_image("immagine.png")
    print("RISULTATO:", result)
