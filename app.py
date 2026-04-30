from flask import Flask
import os
from pathlib import Path
from flask import render_template
from flask import send_from_directory

p = Path('/home/libebcnofne/mediaserver/videos')

app = Flask(__name__)

@app.route('/')
def get_videos():

    films = os.listdir(p)

    mp4 = [f for f in films if f.endswith('.mp4')]

    return render_template("index.html", videos=mp4)

@app.route('/watch/<v>')
def watch_video(v):
    return render_template("player.html", video = v)



@app.route('/video/<filename>')
def serve_video(filename):
    return send_from_directory(p, filename)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)