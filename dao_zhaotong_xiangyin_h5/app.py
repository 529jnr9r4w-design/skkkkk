from flask import Flask, send_from_directory
from pathlib import Path

BASE = Path(__file__).resolve().parent
app = Flask(__name__, static_folder=str(BASE / "assets"))

@app.route("/")
def index():
    return send_from_directory(BASE, "index.html")

@app.route("/assets/<path:filename>")
def assets(filename):
    return send_from_directory(BASE / "assets", filename)

if __name__ == "__main__":
    # 手机与电脑在同一 Wi-Fi 时，把下面控制台显示的本机局域网 IP 地址发给手机即可访问
    app.run(host="0.0.0.0", port=5000, debug=True)
