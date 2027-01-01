# Tamil Speech-to-Text (TinyASR Localhost)

A lightweight, offline-capable Tamil (`ta`) Speech-to-Text web application running on `localhost` using WebAssembly and [TelegramMessenger/TinyASR](https://huggingface.co/TelegramMessenger/TinyASR).

## Features

- **100% On-Device**: Audio is processed locally in your browser via WebAssembly—nothing is sent to external servers.
- **Live Microphone Dictation**: Real-time streaming transcription with word-level timestamps and WAV export.
- **Audio & Video File Transcription**: Drag-and-drop or select any audio/video file to transcribe Tamil speech.
- **Included Models**:
  - `models/ta-te-kn-ml.tzf.gz` — TinyASR Dravidian quantized INT4 model (`ta`)
  - `models/silero_vad.onnx.gz` — Silero Voice Activity Detection
  - `models/tinypar.tpar.gz` — Paragraph segmentation

## Quick Start

```bash
python server.py 8765
```

Then open [http://localhost:8765](http://localhost:8765) in your browser.

> `server.py` sets `Cross-Origin-Opener-Policy: same-origin` and `Cross-Origin-Embedder-Policy: require-corp` headers so multi-threaded WebAssembly (`SharedArrayBuffer`) runs out of the box.

## License & Attribution

- Models from [TelegramMessenger/TinyASR](https://huggingface.co/TelegramMessenger/TinyASR) (Apache 2.0)
- WebAssembly runtime from [dkaraush/tinyasr](https://github.com/dkaraush/tinyasr) (Apache 2.0)
