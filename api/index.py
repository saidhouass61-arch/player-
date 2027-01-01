from flask import Flask, request, jsonify
import yt_dlp

app = Flask(__name__)

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def extract(path):
    url = request.args.get('url')
    if not url:
        return jsonify({'status': 'Server is Running!'}), 200
    
    ydl_opts = {
        'format': 'best[protocol*=m3u8]/best[ext=mp4]/best',
        'quiet': True,
        'no_warnings': True,
        'nocheckcertificate': True,
        'extractor_args': {
            'youtube': {'player_client': ['android', 'ios', 'web']},
            'twitch': {'client_id': ['kimne78kx3ncx6brgo4mv6wki5h1ko']},
        },
        'http_headers': {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
            'Accept-Language': 'en-US,en;q=0.9',
        }
    }
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            stream_url = info.get('url')
            if not stream_url and 'entries' in info:
                stream_url = info['entries'][0].get('url')
            return jsonify({
                'stream_url': stream_url,
                'headers': info.get('http_headers', {})
            })
    except Exception as e:
        return jsonify({'error': str(e)}), 500
