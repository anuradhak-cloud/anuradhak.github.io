# Flask backend that proxies requests to OpenAI (server mode).
# Set environment variable OPENAI_API_KEY before running.
from flask import Flask, request, jsonify, send_from_directory, render_template
import os
import openai

app = Flask(__name__, static_folder='static', static_url_path='/static')

OPENAI_KEY = os.getenv('OPENAI_API_KEY')
if OPENAI_KEY:
    openai.api_key = OPENAI_KEY

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/generate', methods=['POST'])
def generate():
    data = request.get_json() or {}
    word = data.get('word', '').strip()
    genre = data.get('genre', 'Drama')
    length = data.get('length', 'short')  # short, medium, long

    if not word:
        return jsonify({'error': 'No word provided.'}), 400

    # If OpenAI key is configured, call the API. Otherwise return error.
    if OPENAI_KEY:
        prompt = f"""You are an expert screenwriter. Write a {length} {genre} script outline and a short scene based on the single word: '{word}'.
        Provide:
        1) Title
        2) Logline (1-2 sentences)
        3) Characters (brief)
        4) Outline (3-6 bullets)
        5) A short scene (~400-700 words)
        """
        try:
            resp = openai.ChatCompletion.create(
                model='gpt-4o-mini',  # change if needed
                messages=[{'role':'user','content':prompt}],
                max_tokens=800,
                temperature=0.8
            )
            text = resp['choices'][0]['message']['content']
            return jsonify({'result': text})
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    else:
        return jsonify({'error': 'OpenAI API key not configured on server.'}), 500

if __name__ == '__main__':
    app.run(debug=True)
