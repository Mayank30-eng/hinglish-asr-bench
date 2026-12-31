import csv
from pathlib import Path
from time import perf_counter

import whisper

DATA = Path(__file__).parent / "data"


def transcribe(model, clip):
    start = perf_counter()
    result = model.transcribe(str(clip), language="hi", task="transcribe", fp16=False)
    return result["text"].strip(), perf_counter() - start


if __name__ == "__main__":
    with (DATA / "transcripts.csv").open(encoding="utf-8", newline="") as file:
        row = next(r for r in csv.DictReader(file) if r["id"] == "1")

    clip = DATA / "audio" / row["audio_file"]
    model = whisper.load_model("small", device="cpu")
    prediction, seconds = transcribe(model, clip)
    print("Reference:", row["reference_text"])
    print("Prediction:", prediction)
    print(f"Transcription time: {seconds:.2f} seconds")
