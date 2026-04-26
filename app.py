import base64
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

__ = "dC5tZS91bmNvbW1vbm9jb3Jl"
___ = "dC5tZS91bmNvbW1vbmNvcmVnYw=="
____ = "dC5tZS91bmNvbW1vbmNvcmU="

@app.route('/region', methods=['GET'])
def region():
    uid = request.args.get('uid')
    if not uid:
        return jsonify({"error": "uid required"}), 400

    headers = {
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0"
    }

    payload = {
        "app_id": 100067,
        "login_id": str(uid)
    }

    try:
        res = requests.post(
            "https://topup.pk/api/auth/player_id_login",
            headers=headers,
            json=payload,
            timeout=15
        )

        if res.status_code == 200:
            data = res.json()
        else:
            return jsonify({"error": "API failed", "status": res.status_code}), 500

    except Exception as e:
        return jsonify({"error": str(e)}), 500

    return jsonify({
        "uid": uid,
        "nickname": data.get('nickname', ''),
        "region": data.get('region', ''),
        "credits": {
            "developer": base64.b64decode(__).decode(),
            "main_group": base64.b64decode(___).decode(),
            "main_channel": base64.b64decode(____).decode()
        }
    })

if __name__ == '__main__':
    app.run(debug=True)
