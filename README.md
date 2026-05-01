# Raspberry Pi Zero 2W Media Server

Lightweight local video streaming platform built with Flask for Raspberry Pi Zero 2W.

The app scans a local `videos/` folder, displays the available `.mp4` files in a web page, and lets you watch them through the browser using the native HTML5 video player.

---

## Requirements

- Raspberry Pi Zero 2W
- Raspberry Pi OS
- Python 3
- Flask
- A local network connection
- Video files in `.mp4` format

---

## Installation and Deployment

```bash
# Clone the project
git clone git@github.com:AnasKh21/Raspberry-Pi-Zero-Media-Server.git
cd Raspberry-Pi-Zero-Media-Server

# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate

# Install dependencies
pip install flask

# Create videos folder
mkdir -p videos

# (Optional) Add your .mp4 files inside
# videos/sample.mp4

# Run the server
python app.py
