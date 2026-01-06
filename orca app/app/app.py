from flask import Flask, render_template
import socket
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def home():
    return render_template(
        "index.html",
        message="Hello from orca app nira ficha 🚀",
        hostname=socket.gethostname(),
        time=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
