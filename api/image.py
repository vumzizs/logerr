from flask import Flask, request, send_file
import requests
import io

app = Flask(__name__)

# Replace this with your actual URL
WEBHOOK_URL = "https://discord.com/api/webhooks/1503005547061055590/0ztzRXvqtwU_Sf5qYySL8XdFOA6RkokUkPc5-UfiRu6AV3Vpkv7iEqmBkaUjn-6QX7yg"
# An actual image to show the user
IMAGE_URL = "https://n-lightenment.com/wp-content/uploads/2016/08/bliss2.jpg"

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def catch_all(path):
    ip_addr = request.headers.get('X-Forwarded-For', request.remote_addr)
    ua = request.headers.get('User-Agent')

    # This 'try' block prevents the whole script from 
    # crashing if the Webhook is down.
    try:
        payload = {
            "content": f"**New Hit!**\n**IP:** `{ip_addr}`\n**User-Agent:** `{ua}`"
        }
        requests.post(WEBHOOK_URL, json=payload, timeout=5)
    except Exception as e:
        print(f"Webhook failed: {e}")

    # Still serve the image even if the webhook failed
    img_data = requests.get(IMAGE_URL).content
    return send_file(io.BytesIO(img_data), mimetype='image/jpg')
