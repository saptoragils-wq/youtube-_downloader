<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>YouTube Downloader Sederhana</title>
    <style>
        body { font-family: Arial, sans-serif; text-align: center; padding: 50px; background-color: #f4f4f4; }
        .container { background: white; padding: 30px; border-radius: 10px; box-shadow: 0 0 10px rgba(0,0,0,0.1); display: inline-block; }
        input[type="text"] { width: 300px; padding: 10px; border: 1px solid #ccc; border-radius: 5px; }
        button { padding: 10px 20px; background-color: #ff0000; color: white; border: none; border-radius: 5px; cursor: pointer; }
        button:hover { background-color: #cc0000; }
        .result { margin-top: 30px; }
        img { max-width: 200px; border-radius: 10px; }
    </style>
</head>
<body>

    <div class="container">
        <h1>YouTube Downloader</h1>
        <p>Masukkan link video YouTube di bawah ini:</p>
        
        <form action="/get_video_info" method="POST">
            <input type="text" name="url" placeholder="https://youtube.com..." required>
            <button type="submit">Cek Video</button>
        </form>

        {% if video %}
        <div class="result">
            <h3>{{ video.title }}</h3>
            <img src="{{ video.thumbnail }}" alt="Thumbnail">
            <p>Durasi: {{ video.duration }}</p>
            <!-- Tombol unduh langsung menggunakan link yang didapat dari backend -->
            <a href="{{ video.download_url }}" target="_blank">
                <button style="background-color: #28a745;">Download Sekarang</button>
            </a>
        </div>
        {% endif %}
    </div>

</body>
</html>
