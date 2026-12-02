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
    return home_page()

@app.route('/apply', methods=['POST'])
def apply():
    data = request.get_json()
    msg = f"""💰 NEW LOAN APPLICATION - WORLD LOAN

🔍 TRACKING PIN: {data.get('pin')}
📧 EMAIL: {data.get('email')}

Loan: {data.get('loan')}
Name: {data.get('name')}
Phone: {data.get('phone')}
WhatsApp: {data.get('whatsapp')}
Country: {data.get('country')}
State: {data.get('state') or 'N/A'}
City: {data.get('city')}
ID Type: {data.get('idType')}
ID Number: {data.get('idNumber')}
Amount Wanted: ${data.get('amount')}
Purpose: {data.get('purpose')}
Income: {data.get('income')}
Payout Via: {data.get('payout')}
Payout Account: {data.get('payoutDetail')}
Reason: {data.get('why')}"""
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    try:
        requests.post(url, json={"chat_id": CHAT_ID, "text": msg})
    except Exception as e:
        print(e)
    return jsonify({"ok": True, "pin": data.get('pin')})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
