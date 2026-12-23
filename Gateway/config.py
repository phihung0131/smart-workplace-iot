import os

CONFIG = {
    'ADAFRUIT_USERNAME': os.environ.get('ADAFRUIT_USERNAME', ''),
    'ADAFRUIT_KEY': os.environ.get('ADAFRUIT_KEY', ''),
    'FEED_IDS': ['temperature', 'humidity', 'light', 'user', 'led', 'fan', 'auto_mode'],
    'ACCESS_KEY_PICOVOICE': os.environ.get('ACCESS_KEY_PICOVOICE', ''),
}
