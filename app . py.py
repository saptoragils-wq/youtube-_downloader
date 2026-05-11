from flask import Flask, render_template, request
import yt_dlp

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get_video_info', methods=['POST'])
def get_video_info():
    video_url = request.form.get('url')
    
    # Pengaturan yt-dlp
    ydl_opts = {
        'format': 'best', # Mengambil kualitas terbaik
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(video_url, download=False)
            
            # Data yang akan dikirim ke website
            video_data = {
                'title': info.get('title'),
                'thumbnail': info.get('thumbnail'),
                'download_url': info.get('url'), # Direct link dari server YouTube
                'duration': info.get('duration_string')
            }
        return render_template('index.html', video=video_data)
    except Exception as e:
        return f"Terjadi kesalahan: {e}"

if __name__ == '__main__':
    app.run(debug=True)
