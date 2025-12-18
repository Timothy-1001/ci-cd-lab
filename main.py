import os
from flask import Flask

app = Flask(__name__)


@app.route('/')
def hello():
    # Lấy giá trị từ Biến môi trường (Environment Variable)
    # Đây là practice chuẩn để tách biệt Code và Config
    user_name = os.environ.get('USER_NAME', 'Anonymous User')
    api_key = os.environ.get('API_KEY', 'No-Key-Found')

    # Giả lập logic business
    masked_key = '*' * (len(api_key) - 4) + api_key[-4:] if len(api_key) > 4 else '****'

    html_content = f"""
    <h1>DevOps Master Class - Lab 1</h1>
    <p>Hello, <b>{user_name}</b>!</p>
    <p>System is running using Secret Key: <code>{masked_key}</code></p>
    """
    return html_content


if __name__ == "__main__":
    # App chạy trên port 5000
    app.run(host='0.0.0.0', port=5000)