import csv
from pathlib import Path
from subprocess import CalledProcessError

from inspect_audio import inspect_audio

DATA = Path(__file__).parent / "data"


def validate(data):
    ids, filenames = set(), set()
    errors = []
    valid = 0
    with (data / "transcripts.csv").open(encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames != ["id", "audio_file", "reference_text"]:
            return ["Expected header: id,audio_file,reference_text"]

        for row in reader:
            line = reader.line_num
            if None in row or not all((value or "").strip() for value in row.values()):
                errors.append(f"Line {line}: missing or extra field")
                continue

            clip_id = row["id"].strip()
            name = row["audio_file"]
            if clip_id in ids or name in filenames:
                errors.append(f"Line {line}: duplicate ID or filename")
                continue
            ids.add(clip_id)
            filenames.add(name)

            clip = data / "audio" / name
            if clip.name != name or not clip.is_file():
                errors.append(f"Line {line}: missing or invalid filename {name}")
                continue
            try:
                audio = inspect_audio(clip)
                duration = float(audio["duration"])
                if duration <= 0:
                    raise ValueError("Empty clip")
            except (CalledProcessError, KeyError, ValueError):
                errors.append(f"Line {line}: cannot read audio duration for {name}")
                continue
            print(f"OK  {name} | {duration:.2f}s | {audio['sample_rate']} Hz")
            valid += 1

    for clip in sorted((data / "audio").glob("*.m4a")):
        if clip.name not in filenames:
            errors.append(f"Missing transcript: {clip.name}")
    if not ids:
        errors.append("No complete rows found")
    print(f"{valid} valid rows, {len(errors)} issues")
    return errors


if __name__ == "__main__":
    issues = validate(DATA)
    for issue in issues:
        print(issue)
    raise SystemExit(bool(issues))
