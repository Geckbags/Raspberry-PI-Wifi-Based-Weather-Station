from flask import Flask, jsonify
import Adafruit_DHT
import smbus2
import time

app = Flask(__name__)

DHT_SENSOR = Adafruit_DHT.DHT11
DHT_PIN = 4  # GPIO pin where DHT11 is connected

def read_mq135():
    # Assume analog read through ADC (like ADS1115) or direct digital pin
    # Placeholder for actual MQ-135 sensor reading logic
    return 100  # Replace with actual logic

@app.route('/sensor_data', methods=['GET'])
def get_sensor_data():
    humidity, temperature = Adafruit_DHT.read_retry(DHT_SENSOR, DHT_PIN)
    mq135_value = read_mq135()
    
    if humidity is not None and temperature is not None:
        data = {
            "temperature": temperature,
            "humidity": humidity,
            "mq135": mq135_value
        }
    else:
        data = {"error": "Failed to get data"}

    return jsonify(data)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
