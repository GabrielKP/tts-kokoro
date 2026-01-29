import argparse
from pathlib import Path

import numpy as np
import soundfile as sf
from kokoro import KPipeline


def tts(path_text: Path | str, voice: str, lang_code: str, speed: float):
    path_text = Path(path_text)

    # load text
    paragraphs = path_text.read_text().strip()

    # tts each paragraph
    pipeline = KPipeline(lang_code=lang_code)
    generator = pipeline(paragraphs, voice=voice, speed=speed)
    audio_list = list()
    for i, (gs, ps, audio) in enumerate(generator):
        audio_list.append(audio)
    audio = np.concatenate(audio_list, axis=0)
    sf.write(f"{path_text.stem}.wav", audio, 24000)


if __name__ == "__main__":
    args = argparse.ArgumentParser(
        description="text to speech with kokoro, input a text file, and get a wav file as output."
    )
    args.add_argument("path_to_text", type=str, help="path to text file")
    args.add_argument(
        "--voice",
        type=str,
        default="af_heart",
        help="voice, see [voices](https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md)",
    )
    args.add_argument(
        "--lang_code",
        type=str,
        default="a",
        help="language code, see [advanced usage](https://github.com/hexgrad/kokoro?tab=readme-ov-file#advanced-usage)",
    )
    args.add_argument(
        "--speed",
        type=str,
        default=1.0,
        help="speed, see [advanced usage](https://github.com/hexgrad/kokoro?tab=readme-ov-file#advanced-usage)",
    )
    args = args.parse_args()
    tts(
        path_text=args.path_to_text,
        voice=args.voice,
        lang_code=args.lang_code,
        speed=args.speed,
    )
