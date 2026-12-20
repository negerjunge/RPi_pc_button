import os
import time
import hmac
import RPi.GPIO as GPIO

from flask import Flask, request, Response, redirect
#from gpiozero import OutputDevice

app = Flask(__name__)

# Configuration
RELAY_PIN= 27

def press_power_button(duration=0.5):
        GPIO.output(RELAY_PIN, GPIO.HIGH)
        time.sleep(0.5)
        GPIO.output(RELAY_PIN, GPIO.LOW)
#RELAY_ACTIVE_HIGH = (
 #   os.getenv("RELAY_ACTIVE_HIGH", "false").lower() == "true"
#)

USERNAME = "admin"
PASSWORD = "sexinbul69"

# Initialize relay in its inactive state
#relay = OutputDevice(
 #   GPIO_PIN,
  #  active_high=True,
   # initial_value=False,
#)


#relay_lock = threading.Lock()


def authenticated():
    auth = request.authorization

    if not auth:
        return False

    return (
        hmac.compare_digest(auth.username, USERNAME)
        and hmac.compare_digest(auth.password, PASSWORD)
)

@app.route("/", methods=["GET"])
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <meta name="viewport"
              content="width=device-width, initial-scale=1">
        <title>PC Power Controller</title>
        <style>
            body {
                background: #171923;
                color: white;
                font-family: Arial, sans-serif;
                text-align: center;
                padding: 60px 15px;
            }
            .panel {
                max-width: 380px;
                margin: auto;
                padding: 30px;
                background: #252a38;
                border-radius: 15px;
            }
            button {
                background: #16a34a;
                color: white;
                border: none;
                border-radius: 10px;
                padding: 20px 35px;
                font-size: 20px;
                cursor: pointer;
            }
            button:hover {
                background: #15803d;
            }
            p { color: #a0aec0; }
        </style>
    </head>
    <body>
        <div class="panel">
            <h1>PC Power Controller</h1>
            <p>Raspberry Pi 3 B+</p>

            <form action="/power" method="POST">
                <button type="submit">
                    START PC
                </button>
            </form>

            <p>Relay pulse: 500 ms</p>
        </div>
    </body>
    </html>
    """


@app.route("/power", methods=["POST"])
def power():
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(RELAY_PIN, GPIO.OUT)
    time.sleep(0.5)
    GPIO.cleanup()
    print("nih is punih")
    return redirect("/", 302)

if __name__ == "__main__":
    try:
        app.run(host="0.0.0.0")
    finally:
        GPIO.cleanup()
