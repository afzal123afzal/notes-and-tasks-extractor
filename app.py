import os
import requests
from flask import Flask, request, render_template, redirect, url_for, session
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'your-secret-key-change-this-in-production')

GROQ_API_KEY = os.environ.get("GROQ_API_KEY")
GROQ_TRANSCRIPTION_URL = 'https://api.groq.com/openai/v1/audio/transcriptions'
GROQ_CHAT_COMPLETION_URL = 'https://api.groq.com/openai/v1/chat/completions'

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        if 'audio_file' not in request.files:
            return 'No file part'
        file = request.files['audio_file']
        if file.filename == '':
            return 'No selected file'
        if file:
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(filepath)
            
            headers = {
                'Authorization': f'Bearer {GROQ_API_KEY}'
            }
            with open(filepath, 'rb') as audio_file:
                files = {
                    'file': audio_file
                }
                data = {
                    'model': 'whisper-large-v3'
                }
                transcription_response = requests.post(GROQ_TRANSCRIPTION_URL, headers=headers, files=files, data=data)
            
            if transcription_response.status_code == 200:
                transcript_text = transcription_response.json().get('text')
            else:
                return f"Error during transcription: {transcription_response.status_code}, {transcription_response.text}"

            prompt = f"""Extract meeting notes and action items from the following transcript:

Transcript: {transcript_text}

Format the output as follows:

Meeting Notes:
- [Note 1]
- [Note 2]

Action Items:
- [Action Item 1]
- [Action Item 2]
"""

            chat_headers = {
                'Authorization': f'Bearer {GROQ_API_KEY}',
                'Content-Type': 'application/json'
            }
            chat_data = {
                "model": "llama-3.3-70b-versatile", # Using a Groq compatible model for chat completions
                "messages": [
                    {"role": "system", "content": "You are a helpful assistant that extracts meeting notes and action items."},
                    {"role": "user", "content": prompt}
                ]
            }
            chat_completion_response = requests.post(GROQ_CHAT_COMPLETION_URL, headers=chat_headers, json=chat_data)

            if chat_completion_response.status_code == 200:
                extracted_text = chat_completion_response.json().get('choices')[0].get('message').get('content')
            else:
                return f"Error during chat completion: {chat_completion_response.status_code}, {chat_completion_response.text}"

            notes = []
            action_items = []
            section = None

            for line in extracted_text.split('\n'):
                if "Meeting Notes:" in line:
                    section = "notes"
                elif "Action Items:" in line:
                    section = "action_items"
                elif line.startswith('- ') and section == "notes":
                    notes.append(line[2:].strip())
                elif line.startswith('- ') and section == "action_items":
                    action_items.append(line[2:].strip())
            
            # Store results in session and redirect
            session['transcript'] = transcript_text
            session['notes'] = notes
            session['action_items'] = action_items
            
            return redirect(url_for('index'))
    
    # GET request - check session for results, then clear them
    transcript = session.pop('transcript', None)
    notes = session.pop('notes', None)
    action_items = session.pop('action_items', None)
    
    return render_template('index.html', transcript=transcript, notes=notes, action_items=action_items)

if __name__ == '__main__':
    app.run(debug=True)
