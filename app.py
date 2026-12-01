import os, requests
from flask import Flask, request, jsonify
app = Flask(__name__)
BOT_TOKEN = os.environ.get("BOT_TOKEN")
CHAT_ID = os.environ.get("CHAT_ID")

def home_page():
    path = os.path.join(os.path.dirname(__file__), 'index.html')
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()

@app.route('/')
def home():
    return home_page()

@app.route('/<path:path>')
def catch_all(path):
    # Kama mtu akifungua link mbaya kama /Hi Jobs... mrudishe home, sio Not Found
    return home_page()

@app.route('/apply', methods=['POST'])
def apply():
    data = request.get_json()
    msg = f"""🔥 NEW APPLICATION - WORLDWIDE

Job: {data.get('job')}
Name: {data.get('name')}
Phone: {data.get('phone')}
WhatsApp: {data.get('whatsapp')}
Email: {data.get('email')}
PayPal / Cash App: {data.get('paypal') or 'Not provided'}
Tracking Password: {data.get('pin')}
Country: {data.get('country')}
State: {data.get('state') or 'N/A'}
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
