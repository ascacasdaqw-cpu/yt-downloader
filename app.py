from flask import Flask, request, render_template_string
import yt_dlp
import os

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<title>YouTube Downloader</title>

<style>

body{
    background:#0f0f0f;
    color:white;
    font-family:Arial;
    display:flex;
    justify-content:center;
    align-items:center;
    height:100vh;
}

.box{
    width:420px;
    background:#1b1b1b;
    padding:30px;
    border-radius:20px;
    box-shadow:0 0 30px rgba(0,0,0,.5);
}

h1{
    text-align:center;
    margin-bottom:25px;
}

input,select,button{
    width:100%;
    padding:14px;
    margin-top:10px;
    border:none;
    border-radius:12px;
    font-size:16px;
}

input,select{
    background:#2a2a2a;
    color:white;
}

button{
    background:#ff0033;
    color:white;
    cursor:pointer;
    font-weight:bold;
}

button:hover{
    opacity:.9;
}

</style>
</head>

<body>

<div class="box">

<h1>YouTube Downloader</h1>

<form method="POST">

<input name="url" placeholder="YouTube ссылка" required>

<select name="quality">
<option value="360">360p</option>
<option value="720">720p</option>
<option value="1080">1080p</option>
<option value="1440">1440p (2K)</option>
<option value="best">Лучшее</option>
</select>

<input name="start" placeholder="Начало HH:MM:SS">
<input name="end" placeholder="Конец HH:MM:SS">

<button type="submit">
Скачать
</button>

</form>

</div>

</body>
</html>
"""


def time_to_seconds(t):
    h, m, s = map(int, t.split(":"))
    return h * 3600 + m * 60 + s


@app.route("/", methods=["GET", "POST"])
def index():

    if request.method == "POST":

        url = request.form["url"]

        quality = request.form["quality"]

        start = request.form["start"]
        end = request.form["end"]

        quality_map = {
            "360": "bestvideo[height<=360]+bestaudio/best",
            "720": "bestvideo[height<=720]+bestaudio/best",
            "1080": "bestvideo[height<=1080]+bestaudio/best",
            "1440": "bestvideo[height<=1440]+bestaudio/best",
            "best": "bestvideo+bestaudio/best"
        }

        downloads = os.path.expanduser(
            "~/Downloads/%(title)s.%(ext)s"
        )

        ydl_opts = {
            'format': quality_map[quality],
            'outtmpl': downloads,
            'merge_output_format': 'mp4',
            'concurrent_fragment_downloads': 8,
        }

        if start and end:
            ydl_opts['download_ranges'] = yt_dlp.utils.download_range_func(
                None,
                [(time_to_seconds(start), time_to_seconds(end))]
            )

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        return """
        <h1 style='color:white;text-align:center;margin-top:100px'>
        Готово ✅
        </h1>
        """

    return render_template_string(HTML)


app.run(host="0.0.0.0", port=8080)