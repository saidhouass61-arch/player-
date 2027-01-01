from flask import Flask, request, jsonify
import yt_dlp

app = Flask(__name__)

@app.route('/extract')
def extract():
    url = request.args.get('url')
    if not url:
        return jsonify({'error': 'No URL'}), 400
    ydl_opts = {'format': 'best', 'quiet': True, 'no_warnings': True}
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            return jsonify({'stream_url': info.get('url'), 'headers': info.get('http_headers', {})})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
