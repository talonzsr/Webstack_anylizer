import os
from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

# Use a specific port for local development
PORT = 5000

# Initialize Flask app
app = Flask(__name__)

# IMPORTANT: Enable CORS for your client-side app (which runs on a different port/origin) 
# The HTML file will be running directly in your browser, so we allow all origins during development.
CORS(app)

@app.route('/analyze', methods=['POST'])
def analyze_website():
    """
    Acts as a proxy server. It takes a target URL from the client, fetches
    the content, and returns the raw HTML content as text.
    This bypasses the browser's CORS restriction.
    """
    # 1. Get the URL from the JSON payload sent by the client
    try:
        data = request.get_json()
        target_url = data.get('url')
    except Exception:
        return jsonify({"error": "Invalid JSON or missing 'url' parameter"}), 400

    if not target_url:
        return jsonify({"error": "URL parameter is missing."}), 400
    
    # Simple check to ensure a full URL is passed
    if not target_url.startswith('http'):
        target_url = 'https://' + target_url.lstrip('/').replace('https://', '').replace('http://', '')
        
    try:
        # 2. Use the Python 'requests' library to fetch the external site.
        # This is the step that would fail in the browser's JavaScript.
        # Set a reasonable timeout and pretend to be a standard browser user-agent.
        response = requests.get(
            target_url, 
            timeout=10, 
            headers={'User-Agent': 'Mozilla/5.0'}
        )
        response.raise_for_status()  # Raise HTTPError for bad responses (4xx or 5xx)

        # 3. Return the raw HTML text (not JSON) for the client to analyze
        return response.text, 200, {'Content-Type': 'text/plain'}

    except requests.exceptions.RequestException as e:
        # Handle connection errors, DNS failure, timeouts, etc.
        print(f"Error fetching URL: {e}")
        return jsonify({"error": f"Failed to fetch {target_url}. Error: {e}"}), 502

# To run this server:
# 1. Install dependencies: pip install Flask flask-cors requests
# 2. Run the file: python app.py
if __name__ == '__main__':
    print(f"Starting Flask server on http://127.0.0.1:{PORT}")
    app.run(debug=True, port=PORT)