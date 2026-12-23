# Smart Workplace IoT

An IoT system that monitors a workspace and controls its devices: sensor readings, automatic light and fan control, voice commands and face recognition. University project, 2024.

[![Video demo](https://img.youtube.com/vi/6lYAaqe93vk/0.jpg)](https://youtu.be/6lYAaqe93vk)

## Architecture

| Part | Stack | Role |
|---|---|---|
| [`Gateway/`](Gateway) | Python 3.9, PyTorch, OpenCV | Reads sensors, recognizes faces, handles voice commands, syncs with Adafruit IO |
| [`Backend/`](Backend) | Node.js, Express, MongoDB, MQTT, Socket.IO | REST API, sensor history, device state, realtime updates |
| [`Frontend/`](Frontend) | React, Redux, Recharts | Dashboard, device control, usage history |

The full project report is in [`docs/report.pdf`](docs/report.pdf).

## Run locally

You need Node.js, Python 3.9, MongoDB and an [Adafruit IO](https://io.adafruit.com) account.

```sh
# Backend
cd Backend && cp .env.example .env && npm install && npm run dev

# Frontend
cd Frontend && cp .env.example .env && npm install && npm start

# Gateway
cd Gateway && pip install -r requirements.txt
export ADAFRUIT_USERNAME=... ADAFRUIT_KEY=... ACCESS_KEY_PICOVOICE=...
python main.py
```

For face recognition, put photos in `Gateway/known_faces/<name>/`. That folder is ignored by git, so photos stay on your machine.
