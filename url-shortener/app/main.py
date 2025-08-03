import string
import random
import time
from urllib.parse import urlparse
from flask import Flask, request, jsonify, redirect

app = Flask(__name__)


url_store = {}  

def is_valid_url(url):
    try:
        parsed = urlparse(url)
        return parsed.scheme in ('http', 'https') and parsed.netloc
    except Exception:
        return False

def generate_short_code(length=6):
    characters = string.ascii_letters + string.digits
    return ''.join(random.choices(characters, k=length))

@app.route('/')
def home():
    return 'Welcome to the URL Shortener API. Use POST /api/shorten to shorten URLs.'

@app.route('/api/shorten', methods=['POST'])
def shorten_url():
    data = request.get_json()
    original_url = data.get('url')

    if not original_url or not is_valid_url(original_url):
        return jsonify({'error': 'Invalid or missing URL'}), 

    
    while True:
        short_code = generate_short_code()
        if short_code not in url_store:
            break

    
    url_store[short_code] = {
        'url': original_url,
        'created_at': time.time(),
        'clicks': 0
    }

    return jsonify({'short_code': short_code}), 201

@app.route('/<short_code>')
def redirect_short_code(short_code):
    entry = url_store.get(short_code)
    if entry:
        entry['clicks'] += 1
        return redirect(entry['url'])
    return jsonify({'error': 'Short code not found'}), 404

if __name__ == "__main__":
    app.run(debug=True)
