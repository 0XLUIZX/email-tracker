from flask import Flask, send_file, request
import datetime
import os

app = Flask(__name__)

@app.route('/')
def home():
    return "Email Tracker is Running!"

@app.route('/track/<email_id>.png')
def track(email_id):
    log_line = f"{email_id} opened at {datetime.datetime.now()} from {request.remote_addr}\n"
    print(log_line)

    
    with open("opens.log", "a") as f:
        f.write(log_line)

    return send_file("pixel.png", mimetype='image/png')

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
