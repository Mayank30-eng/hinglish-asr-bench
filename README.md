# Hinglish ASR Bench

A small Python project for evaluating speech recognition on Hindi–English recordings. It validates audio and references, then compares one local Whisper prediction with its human transcript.

## Setup

Install Python 3 and FFmpeg (including ffprobe). From the project root on macOS:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
mkdir -p data/audio
```

Save your first recording as `data/audio/clip_001.m4a`. Create `data/transcripts.csv` with the following structure, replacing the example with what you actually said.

```csv
id,audio_file,reference_text
1,clip_001.m4a,"Aaj meeting kitne baje hai?"
```

## Run

```sh
python inspect_audio.py
python read_dataset.py
python validate_dataset.py
python transcribe.py
```

Validation checks the dataset. Transcription runs only on row ID 1 using multilingual Whisper Small on CPU with a Hindi language hint. The first run downloads model weights if needed. Audio stays local. Timing excludes model loading.

Whisper may produce Devanagari while references use Roman script. Script normalization and word error rate scoring are still pending.

## Privacy

Recordings, CSV files, environment files and model weights are ignored by Git. No API key is required.
