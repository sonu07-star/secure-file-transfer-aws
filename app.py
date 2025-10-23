from flask import Flask, request, render_template
import boto3
import config
import botocore
from dotenv import load_dotenv
load_dotenv()

app = Flask(__name__)

s3_client = boto3.client(
    "s3",
    region_name=config.AWS_REGION,
    aws_access_key_id=config.AWS_ACCESS_KEY,
    aws_secret_access_key=config.AWS_SECRET_KEY,
    config=botocore.client.Config(signature_version='s3v4')
)

@app.route("/")
def index():
    return render_template("upload.html")

@app.route("/upload", methods=["POST"])
def upload():
    file = request.files["file"]
    if file:
        s3_client.upload_fileobj(
            file,
            config.S3_BUCKET,
            file.filename,
            ExtraArgs={
                "ServerSideEncryption": "aws:kms",
                "SSEKMSKeyId": config.KMS_KEY_ID
            }
        )
        return "File uploaded securely!"
    return "No file selected."

@app.route("/download")
def download():
    files = s3_client.list_objects_v2(Bucket=config.S3_BUCKET).get("Contents", [])
    urls = {}
    for obj in files:
        url = s3_client.generate_presigned_url(
            "get_object",
            Params={"Bucket": config.S3_BUCKET, "Key": obj["Key"]},
            ExpiresIn=60
        )
        urls[obj["Key"]] = url
    return render_template("download.html", files=urls)

if __name__ == "__main__":
    app.run(debug=True)
