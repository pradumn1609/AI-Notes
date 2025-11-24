import os
import torch
from flask import Flask, render_template, request, jsonify, send_file
from werkzeug.utils import secure_filename
import whisper
from transformers import pipeline
import re

app = Flask(__name__)

UPLOAD_FOLDER = 'audio_samples'
ALLOWED_EXTENSIONS = {'wav', 'mp3', 'ogg', 'm4a'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

whisper_model = None
summarizer = None


def load_models():
    global whisper_model, summarizer

    print("Loading Whisper model (base)...")
    whisper_model = whisper.load_model("base")

    print("Loading summarization pipeline...")
    summarizer = pipeline(
        "summarization",
        model="facebook/bart-large-cnn",
        device=-1
    )

    print("Models loaded successfully!")


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def clean_hinglish_text(text):
    replacements = {
        'aur': 'and',
        'ki': 'that',
        'ka': 'of',
        'ke': 'of',
        'hai': 'is',
        'hain': 'are',
        'tha': 'was',
        'the': 'were',
        'ko': 'to',
        'se': 'from',
        'me': 'in',
        'par': 'on',
        'ya': 'or',
        'nahi': 'not',
        'kya': 'what',
        'kaise': 'how',
        'kab': 'when',
        'kahan': 'where',
        'kyun': 'why',
        'kyuki': 'because',
        'lekin': 'but',
        'acha': 'good',
        'bhi': 'also',
        'abhi': 'now',
        'phir': 'then',
        'bahut': 'very',
        'thoda': 'little',
        'jyada': 'more',
        'kam': 'less',
    }

    text = text.strip()
    text = re.sub(r'\s+', ' ', text)

    words = text.split()
    cleaned_words = []
    for word in words:
        lower_word = word.lower()
        if lower_word in replacements:
            cleaned_words.append(replacements[lower_word])
        else:
            cleaned_words.append(word)

    cleaned_text = ' '.join(cleaned_words)

    cleaned_text = re.sub(r'[^\w\s.,!?-]', '', cleaned_text)

    return cleaned_text


def transcribe_audio(audio_path):
    print(f"Transcribing audio: {audio_path}")
    result = whisper_model.transcribe(audio_path)
    return result['text']


def summarize_text(text):
    print("Generating summary...")

    max_chunk_length = 1024

    if len(text) > max_chunk_length:
        chunks = [text[i:i+max_chunk_length] for i in range(0, len(text), max_chunk_length)]
    else:
        chunks = [text]

    summaries = []
    for chunk in chunks:
        if len(chunk.split()) < 50:
            summaries.append(chunk)
            continue

        try:
            summary = summarizer(
                chunk,
                max_length=150,
                min_length=30,
                do_sample=False
            )
            summaries.append(summary[0]['summary_text'])
        except Exception as e:
            print(f"Error summarizing chunk: {e}")
            summaries.append(chunk)

    final_summary = ' '.join(summaries)
    return final_summary

def process_audio_file(audio_path):
    """
    Reuses your existing functions to process any audio file.
    """
    transcription = transcribe_audio(audio_path)
    cleaned_text = clean_hinglish_text(transcription)
    summary = summarize_text(cleaned_text)

    return {
        'transcription': transcription,
        'cleaned_text': cleaned_text,
        'summary': summary
    }



@app.route('/')
def index():
    return render_template('index.html')


@app.route('/process', methods=['POST'])
def process_audio():
    try:
        if 'audio_file' not in request.files:
            return jsonify({'error': 'No audio file uploaded'}), 400

        file = request.files['audio_file']

        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400

        if not allowed_file(file.filename):
            return jsonify({'error': 'Invalid file type. Please upload .wav, .mp3, .ogg, or .m4a'}), 400

        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        transcription = transcribe_audio(filepath)

        cleaned_text = clean_hinglish_text(transcription)

        summary = summarize_text(cleaned_text)

        os.remove(filepath)

        return jsonify({
            'success': True,
            'transcription': transcription,
            'cleaned_text': cleaned_text,
            'summary': summary
        })

    except Exception as e:
        print(f"Error processing audio: {e}")
        return jsonify({'error': str(e)}), 500




from yt_dlp import YoutubeDL
import uuid
import glob

@app.route('/process_youtube', methods=['POST'])
def process_youtube():
    try:
        data = request.json
        yt_url = data.get("url")

        if not yt_url:
            return jsonify({"success": False, "error": "YouTube URL missing"}), 400

        # unique ID
        temp_id = str(uuid.uuid4())

        # Use dynamic extension
        outtmpl = os.path.join(UPLOAD_FOLDER, f"temp_{temp_id}.%(ext)s")

        ydl_opts = {
            "format": "bestaudio/best",
            "outtmpl": outtmpl,
            "quiet": False,
            "no_warnings": False,
            "postprocessors": [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            }],
        }

        # Download audio
        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([yt_url])

        # detect the actual output file
        pattern = os.path.join(UPLOAD_FOLDER, f"temp_{temp_id}.*")
        files = glob.glob(pattern)

        if not files:
            return jsonify({"success": False, "error": "Download failed: output file not created"}), 500

        # Prefer mp3 else fallback
        mp3_files = [f for f in files if f.lower().endswith(".mp3")]
        audio_path = mp3_files[0] if mp3_files else files[0]

        print("Downloaded audio file:", audio_path)

        # Reuse your pipeline
        result = process_audio_file(audio_path)

        # cleanup
        for f in files:
            try:
                os.remove(f)
            except:
                pass

        return jsonify({
            "success": True,
            "transcription": result["transcription"],
            "cleaned_text": result["cleaned_text"],
            "summary": result["summary"]
        })

    except Exception as e:
        return jsonify({"success": False, "error": str(e)})



@app.route('/download', methods=['POST'])
def download_notes():
    try:
        data = request.json
        summary = data.get('summary', '')

        notes_path = os.path.join(UPLOAD_FOLDER, 'lecture_notes.txt')
        with open(notes_path, 'w', encoding='utf-8') as f:
            f.write("HINGLISH LECTURE NOTES\n")
            f.write("=" * 50 + "\n\n")
            f.write(summary)

        return send_file(
            notes_path,
            as_attachment=True,
            download_name='lecture_notes.txt',
            mimetype='text/plain'
        )

    except Exception as e:
        print(f"Error creating download: {e}")
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    print("Starting Hinglish Lecture Notes Generator...")
    load_models()
    app.run(debug=True, host='0.0.0.0', port=5000)
