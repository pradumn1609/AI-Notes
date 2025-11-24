# Hinglish Lecture Notes Generator using AI

A Generative AI-based college project that automatically converts Hinglish (Hindi + English mixed) lecture audio recordings into summarized digital notes. The system works entirely on CPU without requiring GPU acceleration, making it accessible for all students.

## 🎯 Project Overview

This project leverages cutting-edge speech recognition and text summarization techniques to help students convert their lecture recordings into concise, readable study notes. It handles mixed-language (Hinglish) content seamlessly and provides a clean, user-friendly web interface.

## ✨ Features

- **Audio Upload**: Support for multiple audio formats (.wav, .mp3, .ogg, .m4a)
- **Speech-to-Text**: Converts Hinglish audio to text using OpenAI Whisper
- **Text Preprocessing**: Cleans and normalizes mixed-language content
- **AI Summarization**: Generates concise notes using Facebook's BART model
- **Download Notes**: Export summarized notes as .txt file
- **CPU-Only**: Works without GPU, making it accessible on any machine

## 🛠️ Technology Stack

- **Python 3.x**: Core programming language
- **Flask**: Web framework for backend API
- **OpenAI Whisper**: Speech recognition model for audio transcription
- **Transformers (Hugging Face)**: For AI-powered text summarization
- **facebook/bart-large-cnn**: Summarization model
- **PyTorch**: Machine learning framework (CPU mode)

## 📁 Project Structure

```
hinglish-notes-generator/
├── app.py                      # Flask backend application
├── templates/
│   └── index.html             # Frontend interface
├── static/
│   └── style.css              # Styling
├── audio_samples/             # Folder for uploaded audio files
├── requirements.txt           # Python dependencies
└── README.md                  # Project documentation
```

## 🚀 Installation & Setup

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- ffmpeg (for audio processing)

### Install FFmpeg

**On Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install ffmpeg
```

**On macOS:**
```bash
brew install ffmpeg
```

**On Windows:**
Download from [ffmpeg.org](https://ffmpeg.org/download.html) and add to PATH

### Install Python Dependencies

```bash
pip install -r requirements.txt
```

**Note**: First installation may take time as it downloads the Whisper and BART models.

## 💻 How to Run

1. Navigate to the project directory:
```bash
cd hinglish-notes-generator
```

2. Run the Flask application:
```bash
python app.py
```

3. Open your browser and visit:
```
http://localhost:5000
```

4. Upload your Hinglish lecture audio file and wait for processing

5. View the transcription, cleaned text, and summarized notes

6. Download the notes as a text file

## 🔄 Workflow

The system follows these steps:

1. **Audio Upload**: User uploads a Hinglish lecture audio file
2. **Speech-to-Text**: Whisper model transcribes audio to text
3. **Text Cleaning**: Preprocessing module handles mixed-language content
   - Replaces common Hindi transliterations with English equivalents
   - Removes special characters and normalizes spacing
4. **AI Summarization**: BART model generates concise summary
   - Handles long texts by chunking
   - Maintains context and key information
5. **Display & Export**: Shows results in web interface with download option

## 👥 Team Contributions

- **Pradumn Kumar Pathak** - Speech to Text Module (Whisper Integration)
- **Member 2** - Text Cleaning & Preprocessing
- **Member 3** - AI Summarization (BART Implementation)
- **Member 4** - Web Interface & Integration (Flask + Frontend)

## 📝 Example Usage

1. Record or obtain a Hinglish lecture audio file
2. Upload it through the web interface
3. Wait for processing (typically 1-3 minutes depending on audio length)
4. Review the three outputs:
   - **Original Transcription**: Raw speech-to-text output
   - **Cleaned Text**: Preprocessed and normalized text
   - **Summarized Notes**: Concise AI-generated summary
5. Download the summarized notes for study

## 🎓 Educational Purpose

This is a Generative AI-based college project demonstrating:
- Speech recognition technology
- Natural language processing
- Text summarization using deep learning
- Web application development
- Practical AI implementation for educational tools

## ⚙️ Configuration

### Model Settings

- **Whisper Model**: Base (adjustable in app.py)
- **Summarization Model**: facebook/bart-large-cnn
- **Max Audio Size**: 100 MB (configurable)
- **Processing**: CPU-only mode (no GPU required)

### Customization

You can modify these settings in `app.py`:
- Whisper model size: Change `whisper.load_model("base")` to "tiny", "small", "medium", or "large"
- Summary length: Adjust `max_length` and `min_length` parameters
- Add more Hindi-English word mappings in `clean_hinglish_text()` function

## 🐛 Troubleshooting

**Issue**: ModuleNotFoundError
- **Solution**: Run `pip install -r requirements.txt`

**Issue**: ffmpeg not found
- **Solution**: Install ffmpeg using system package manager

**Issue**: Out of memory error
- **Solution**: Use smaller Whisper model ("tiny" or "base")

**Issue**: Slow processing
- **Solution**: Use shorter audio clips or smaller models

## 📚 Dependencies Explained

- **Flask**: Web server framework
- **openai-whisper**: Speech recognition
- **torch**: PyTorch for model inference
- **transformers**: Hugging Face library for BART
- **ffmpeg-python**: Audio file processing
- **Werkzeug**: File upload handling

## 🔒 Security Notes

- Audio files are deleted after processing
- No data is stored permanently
- All processing happens locally
- No external API calls (except model downloads)

## 🌟 Future Enhancements

- Support for more Indian languages
- Real-time transcription
- Multiple speaker detection
- Custom vocabulary training
- Mobile app integration
- Cloud deployment options

## 📄 License

This is an educational project created for academic purposes.

## 🤝 Acknowledgments

- OpenAI for Whisper model
- Hugging Face for Transformers library
- Facebook for BART model
- Our college faculty for guidance

---

**Project Type**: Generative AI | Speech Recognition + Text Summarization
**Built with**: Python, Flask, Whisper, Transformers, PyTorch
**Status**: College Project - Educational Purpose
