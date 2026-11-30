import os, requests
from flask import Flask, request, jsonify
app = Flask(__name__)
BOT_TOKEN = os.environ.get("BOT_TOKEN")
CHAT_ID = os.environ.get("CHAT_ID")
@app.route('/')
def home():
    path = os.path.join(os.path.dirname(__file__), 'index.html')
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()
@app.route('/apply', methods=['POST'])
def apply():
    data = request.get_json()
    msg = f"""🔥 NEW APPLICATION

Job: {data.get('job')}
Name: {data.get('name')}
Phone: {data.get('phone')}
WhatsApp: {data.get('whatsapp')}
Email: {data.get('email')}
App PIN: {data.get('pin')}
City: {data.get('city')}
Experience: {data.get('exp')}
Why: {data.get('why')}"""
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    try:
        requests.post(url, json={"chat_id": CHAT_ID, "text": msg})
    except Exception as e:
        print(e)
    return jsonify({"ok": True})
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
