import argparse
import shutil
import subprocess
from pathlib import Path


def wav_to_mp3(input_wav: str, output_mp3: str, bitrate: str) -> None:
    if shutil.which("ffmpeg") is None:
        raise RuntimeError("ffmpeg not found in PATH")

    cmd = [
        "ffmpeg",
        "-y",
        "-i",
        input_wav,
        "-codec:a",
        "libmp3lame",
        "-b:a",
        bitrate,
        output_mp3,
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(result.stderr.strip() or "ffmpeg failed")


def main() -> None:
    parser = argparse.ArgumentParser(description="Convert WAV to MP3 using ffmpeg.")
    parser.add_argument("input_wav", help="Input WAV file")
    parser.add_argument(
        "output_mp3",
        nargs="?",
        default=None,
        help="Output MP3 path (default: same name as input)",
    )
    parser.add_argument(
        "--bitrate",
        default="192k",
        help="MP3 bitrate (default: 192k)",
    )
    args = parser.parse_args()

    input_path = Path(args.input_wav)
    output = args.output_mp3 or str(input_path.with_suffix(".mp3"))
    wav_to_mp3(str(input_path), output, args.bitrate)
    print(f"MP3 written: {output}")


if __name__ == "__main__":
    main()
