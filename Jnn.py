from flask import Flask, request, jsonify
import requests, re

app = Flask(__name__)

@app.route("/id", methods=["GET"])
def get_id():
    user = request.args.get("user") 

    if not user:
        return jsonify({
            "error": "يرجى إرسال اليوزر مثل: /id?user=renz",
            "by": "@RENZPY",
            "channel": "@tool_renz_py"
        }), 400

    url = "https://lookup-id.com/"
    headers = {
        "origin": "https://lookup-id.com",
        "referer": "https://lookup-id.com/",
        "content-type": "application/x-www-form-urlencoded",
        "user-agent": "Mozilla/5.0 (Linux; Android 10; K)",
    }

    data = {
        "fburl": f"https://www.facebook.com/{user}",
        "check": "Lookup"
    }

    try:
        r = requests.post(url, headers=headers, data=data, timeout=10)
        html = r.text
    except Exception as e:
        return jsonify({
            "error": "لم يتم الاتصال بالموقع",
            "by": "@RENZPY",
            "channel": "@tool_renz_py"
        }), 500

    match = re.search(r'\b\d{5,}\b', html)
    if match:
        return jsonify({
            "user": user,
            "id": match.group(),
            "by": "@RENZPY CH:@tool_renz_py",
            
        })
    else:
        return jsonify({
            "error": "تعذر استخراج ID — تحقق من اليوزر أو VPN",
            "by": "@RENZPY",
            "channel": "@tool_renz_py"
        }), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)