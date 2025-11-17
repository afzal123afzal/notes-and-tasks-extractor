# Meeting Notes and Action Items Extractor

A Flask web application that automatically transcribes meeting audio files and extracts structured meeting notes and action items using AI-powered transcription and natural language processing.

## 🎯 Features

- **Audio Transcription**: Upload audio files and get accurate transcriptions using Groq's Whisper Large V3 model
- **Intelligent Extraction**: Automatically extracts meeting notes and action items from transcripts using Llama 3.3 70B model
- **Modern UI**: Beautiful, responsive web interface with drag-and-drop file upload
- **Real-time Processing**: Fast transcription and extraction powered by Groq's high-performance API
- **Structured Output**: Clean, organized display of transcripts, notes, and action items

## 🚀 Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.8+** (Python 3.12 recommended)
- **pip** (Python package manager)
- **Groq API Key** ([Get one here](https://console.groq.com/))

## 📦 Installation

1. **Clone the repository** (or navigate to the project directory):
   ```bash
   cd Notes_and_Tasks_Extractor
   ```

2. **Create a virtual environment**:
   ```bash
   python3 -m venv venv
   ```

3. **Activate the virtual environment**:
   - On Linux/Mac:
     ```bash
     source venv/bin/activate
     ```
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## ⚙️ Configuration

1. **Create a `.env` file** in the project root directory:
   ```bash
   touch .env
   ```

2. **Add your API credentials** to the `.env` file:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   SECRET_KEY=your_secret_key_for_flask_sessions
   ```

   **Note**: 
   - Replace `your_groq_api_key_here` with your actual Groq API key
   - Replace `your_secret_key_for_flask_sessions` with a secure random string (you can generate one using Python: `python -c "import secrets; print(secrets.token_hex(32))"`)

## 🏃 Running the Application

1. **Make sure your virtual environment is activated**

2. **Run the Flask application**:
   ```bash
   python app.py
   ```

3. **Open your web browser** and navigate to:
   ```
   http://localhost:5000
   ```

4. **Upload an audio file**:
   - Click "Choose Audio File" or drag and drop an audio file
   - Click "Process Audio"
   - Wait for the transcription and extraction to complete
   - View your meeting notes and action items!

## 📁 Project Structure

```
Notes_and_Tasks_Extractor/
│
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── .env                  # Environment variables (not in git)
├── .gitignore           # Git ignore rules
├── README.md            # This file
│
├── templates/
│   └── index.html       # Frontend HTML template
│
└── uploads/             # Directory for uploaded audio files
    └── .gitkeep         # Keeps directory in git
```

## 🛠️ Technologies Used

- **Backend**:
  - [Flask](https://flask.palletsprojects.com/) - Web framework
  - [Requests](https://requests.readthedocs.io/) - HTTP library for API calls
  - [python-dotenv](https://pypi.org/project/python-dotenv/) - Environment variable management

- **APIs**:
  - [Groq API](https://console.groq.com/) - AI transcription and chat completion
    - Whisper Large V3 - Audio transcription
    - Llama 3.3 70B Versatile - Text extraction and analysis

- **Frontend**:
  - Bootstrap 5.3.3 - CSS framework
  - Font Awesome 6.4.0 - Icons
  - Google Fonts (Inter) - Typography
  - Vanilla JavaScript - Client-side interactions

## 📝 API Endpoints

### POST `/`
- **Purpose**: Upload and process audio file
- **Method**: POST
- **Content-Type**: multipart/form-data
- **Parameters**:
  - `audio_file`: Audio file to transcribe
- **Response**: Redirects to GET `/` with results in session

### GET `/`
- **Purpose**: Display upload form and results
- **Method**: GET
- **Response**: HTML page with upload form and/or extracted results

## 🔧 How It Works

1. **Audio Upload**: User uploads an audio file through the web interface
2. **Transcription**: The audio file is sent to Groq's Whisper API for transcription
3. **Extraction**: The transcript is analyzed by Llama 3.3 70B to extract:
   - Meeting notes (key points discussed)
   - Action items (tasks and follow-ups)
4. **Display**: Results are formatted and displayed in a clean, organized interface

## 🎨 Supported Audio Formats

The application accepts any audio format supported by Groq's Whisper API, including:
- MP3
- WAV
- M4A
- FLAC
- OGG
- And more...

## ⚠️ Important Notes

- **API Limits**: Be aware of your Groq API rate limits and usage quotas
- **File Size**: Large audio files may take longer to process
- **Security**: Never commit your `.env` file to version control (it's already in `.gitignore`)
- **Production**: Change the `SECRET_KEY` and disable debug mode before deploying to production

## 🐛 Troubleshooting

### Issue: "Error during transcription"
- **Solution**: Check that your `GROQ_API_KEY` is correctly set in the `.env` file
- Verify your API key is valid and has sufficient credits

### Issue: "No file part" or "No selected file"
- **Solution**: Ensure you've selected an audio file before clicking "Process Audio"

### Issue: Module not found errors
- **Solution**: Make sure your virtual environment is activated and all dependencies are installed:
  ```bash
  pip install -r requirements.txt
  ```

### Issue: Port already in use
- **Solution**: Change the port in `app.py`:
  ```python
  app.run(debug=True, port=5001)
  ```

## 📄 License

This project is open source and available for personal and educational use.

## 🙏 Acknowledgments

- [Groq](https://groq.com/) for providing fast AI inference APIs
- [Flask](https://flask.palletsprojects.com/) for the web framework
- [OpenAI Whisper](https://openai.com/research/whisper) for transcription technology
- [Meta Llama](https://llama.meta.com/) for the language model

## 📧 Support

For issues, questions, or contributions, please open an issue on the repository.

---

**Happy Meeting Note Taking! 📝🎤**


