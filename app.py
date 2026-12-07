from flask import Flask

app = Flask(__name__)


@app.route("/")
def index():
    return (
        "<h1>Lab 5.1 CI/CD Pipeline Demo</h1>"
        "<p>Automated build, static analysis, Docker image, and Rancher deployment active.</p>"
    )


@app.route("/health")
def health():
    return {"status": "healthy", "service": "lab5-1-app"}, 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)