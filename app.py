import os
from flask import Flask

app = Flask(__name__)


@app.get("/")
def index():
    return {"message": "App is running", "hello_url": "/hello"}


@app.get("/hello")
def home():
    return "Hello from Kubernetes in AWS"


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port, debug=False)
