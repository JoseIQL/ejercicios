from flask import Flask, render_template, request, redirect
import boto3
import time
from config import Config

app = Flask(__name__)
app.config.from_object(Config)


def s3_client():
    return boto3.client(
        's3',
        region_name=Config.S3_REGION,
        aws_access_key_id=Config.AWS_ACCESS_KEY,
        aws_secret_access_key=Config.AWS_SECRET_KEY
    )


def upload_file_to_s3(file, filename):
    s3 = s3_client()
    try:
        s3.upload_fileobj(file, Config.S3_BUCKET, filename)

        url = f"https://{Config.S3_BUCKET}.s3.{Config.S3_REGION}.amazonaws.com/{filename}"
        print(f"Imagen subida: {url}")
        return url

    except Exception as e:
        print("Error subiendo archivo:", e)
        return None

def list_s3_files():
    print("Listando archivos en S3...")
    s3 = s3_client()

    response = s3.list_objects_v2(Bucket=Config.S3_BUCKET, Prefix='img/')
    files = response.get('Contents', [])

    sections = {}
    for f in files:
        key = f['Key']
        if key.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.jfif')):
            parts = key.split('/')
            if len(parts) > 2:
                section = parts[1]
            else:
                section = "otros"

            url = f"https://{Config.S3_BUCKET}.s3.{Config.S3_REGION}.amazonaws.com/{key}"
            sections.setdefault(section, []).append(url)

    for default_section in ["banners", "cards", "carrousel", "contacto", "uploads", "otros"]:
        sections.setdefault(default_section, [])

    print(f"Secciones detectadas: {list(sections.keys())}")
    return sections





@app.route("/")
def index():
    images = list_s3_files()
    return render_template("gallery.html", images=images)

@app.route("/upload", methods=["POST"])
def upload():
    file = request.files.get("image")
    folder = request.form.get("folder", "uploads")
    if file:
        filename = f"img/{folder}/{int(time.time())}_{file.filename}"
        uploaded_url = upload_file_to_s3(file, filename)
        if uploaded_url:
            print("Subida exitosa:", uploaded_url)
    return redirect("/")



if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)
