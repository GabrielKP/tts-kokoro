# tts-kokoro

cli wrapper for [kokoro](https://huggingface.co/hexgrad/Kokoro-82M#usage):

Text to speech with kokoro, input a text file, and get a wav file as output.

### usage

```sh
git clone git@github.com:GabrielKP/tts-kokoro.git
cd tts-kokoro

uv run tts.py [-h] [--voice VOICE] [--lang_code LANG_CODE] [--speed SPEED] path_to_text
```

### arguments

```
positional arguments:
  path_to_text          path to text file

options:
  -h, --help            show this help message and exit
  --voice VOICE         voice, see [voices](https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md)
  --lang_code LANG_CODE
                        language code, see [advanced usage](https://github.com/hexgrad/kokoro?tab=readme-ov-file#advanced-usage)
  --speed SPEED         speed, see [advanced usage](https://github.com/hexgrad/kokoro?tab=readme-ov-file#advanced-usage)
```

### on macos with apple silicon

```sh
PYTORCH_ENABLE_MPS_FALLBACK=1 uv run tts.py path_to_your.txt
```

# Kokoro
* https://github.com/hexgrad/kokoro
