import json
import subprocess
from pathlib import Path


def inspect_audio(clip):
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "a:0",
         "-show_entries", "stream=duration,sample_rate,channels",
         "-of", "json", str(clip)],
        capture_output=True, text=True, check=True,
    )
    streams = json.loads(result.stdout)["streams"]
    if not streams:
        raise ValueError("No audio track")
    return streams[0]


if __name__ == "__main__":
    clip = Path(__file__).parent / "data" / "audio" / "clip_001.m4a"
    audio = inspect_audio(clip)
    print(f"Duration: {float(audio['duration']):.2f} seconds")
    print(f"Sample rate: {audio['sample_rate']} Hz")
    print(f"Channels: {audio['channels']}")
    print(f"File size: {clip.stat().st_size:,} bytes")
