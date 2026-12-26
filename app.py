
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>VELSTRUM</title>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <style>
            body {
                background: #0B1B35;
                color: #F3F0E8;
                font-family: Arial;
                text-align: center;
                padding: 60px 20px;
            }
            h1 { color: #D4AF62; }
            button {
                background: #D4AF62;
                border: none;
                padding: 14px 30px;
                border-radius: 8px;
                font-weight: bold;
            }
        </style>
    </head>
    <body>
        <h1>👑 VELSTRUM</h1>
        <p>RISE BEYOND.</p>
        <h2>Welcome to VELSTRUM</h2>
        <p>Your journey starts here.</p>
        <button>GET STARTED</button>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run()
