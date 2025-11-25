
const fileInput = document.getElementById('audioFile');
const uploadBtn = document.getElementById('uploadBtn');
const ytBtn = document.getElementById('ytBtn');
const ytLinkInput = document.getElementById('ytLink');
const statusEl = document.getElementById('status');
const transcriptionEl = document.getElementById('transcription');
const cleanedEl = document.getElementById('cleaned');
const summaryEl = document.getElementById('summary');
const downloadBtn = document.getElementById('downloadBtn');
let currentSummary = '';

function setStatus(text, cls='') {
  statusEl.textContent = text;
  statusEl.className = 'status ' + (cls || '');
}

uploadBtn.addEventListener('click', async () => {
  const file = fileInput.files[0];
  if (!file) { setStatus('Please choose an audio file', 'error'); return; }

  setStatus('Uploading and processing... This may take a while', 'info');
  uploadBtn.disabled = true;
  const fd = new FormData();
  fd.append('audio_file', file);

  try {
    const res = await fetch('/process', { method: 'POST', body: fd });
    const data = await res.json();
    if (data.success) {
      transcriptionEl.textContent = data.transcription || '';
      cleanedEl.textContent = data.cleaned_text || '';
      summaryEl.textContent = data.summary || '';
      currentSummary = data.summary || '';
      setStatus('Notes ready', 'success');
    } else {
      setStatus('Error: ' + (data.error || 'Processing failed'), 'error');
    }
  } catch (err) {
    setStatus('Network error: ' + err.message, 'error');
  } finally {
    uploadBtn.disabled = false;
  }
});

ytBtn.addEventListener('click', async () => {
  const url = ytLinkInput.value.trim();
  if (!url) { setStatus('Please paste a YouTube link', 'error'); return; }
  setStatus('Downloading and processing YouTube audio... This may take a while', 'info');
  ytBtn.disabled = true;
  try {
    const res = await fetch('/process_youtube', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({ url })
    });
    const data = await res.json();
    if (data.success) {
      transcriptionEl.textContent = data.transcription || '';
      cleanedEl.textContent = data.cleaned_text || '';
      summaryEl.textContent = data.summary || '';
      currentSummary = data.summary || '';
      setStatus('YouTube notes generated', 'success');
    } else {
      setStatus('Error: ' + (data.error || 'Processing failed'), 'error');
    }
  } catch (err) {
    setStatus('Network error: ' + err.message, 'error');
  } finally {
    ytBtn.disabled = false;
  }
});

downloadBtn.addEventListener('click', async () => {
  if (!currentSummary) { setStatus('No summary available to download', 'error'); return; }
  try {
    const res = await fetch('/download', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({ summary: currentSummary })
    });
    if (!res.ok) { setStatus('Download failed', 'error'); return; }
    const blob = await res.blob();
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a'); a.href = url; a.download = 'lecture_notes.txt'; a.click();
    URL.revokeObjectURL(url);
    setStatus('Downloaded', 'success');
  } catch (err) {
    setStatus('Download error: ' + err.message, 'error');
  }
});


const fileDrop = document.getElementById('fileDrop');
fileDrop.addEventListener('dragover', (e) => { e.preventDefault(); fileDrop.classList.add('drag'); });
fileDrop.addEventListener('dragleave', () => fileDrop.classList.remove('drag'));
fileDrop.addEventListener('drop', (e) => {
  e.preventDefault();
  fileDrop.classList.remove('drag');
  const f = e.dataTransfer.files[0];
  if (f) fileInput.files = e.dataTransfer.files;
});
