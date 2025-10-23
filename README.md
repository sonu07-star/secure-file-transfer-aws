# Secure File Transfer System on AWS

A cloud-based Python Flask app that allows secure file uploads and downloads using AWS S3, AWS KMS, and IAM-based access control.

## 🔐 Features
- Upload files with **SSE-KMS encryption**
- Download securely via **pre-signed URLs**
- Enforced **AWS Signature Version 4**
- Secure access via **IAM roles and policies**

## 🛠️ Tech Stack
- Python Flask
- AWS S3 + AWS KMS
- Boto3 + Signature V4
- IAM-based access control

## ⚙️ Setup Instructions

1. Clone the repo and create `.env`:
```
AWS_ACCESS_KEY_ID=your-access-key
AWS_SECRET_ACCESS_KEY=your-secret-key
```

2. Update `config.py` with your:
   - Bucket name
   - KMS Key ID

3. Install requirements:
```
pip install -r requirements.txt
```

4. Run the app:
```
python app.py
```

5. Open in browser:
```
http://127.0.0.1:5000
```

## ✅ Security Best Practices
- Uses pre-signed URLs (short-lived download access)
- Uses KMS for encryption at rest (AES-256)
- Transport encryption via HTTPS (when hosted with TLS)
- No hardcoded keys — credentials come from `.env`

## 📁 Folder Structure
```
.
├── app.py
├── config.py
├── .env.example
├── requirements.txt
├── templates/
│   ├── upload.html
│   └── download.html
```
