# AuraEar

> **Bidirectional Context-Aware AI Personal Radio** — Listening to both **the world around you** (ambient acoustic scenes, lighting, weather, time) and **you** (natural voice feedback, physiological state, listening habits) to curate an adaptive, low-friction audio stream.

## Overview

Traditional music apps rely on static playlists or passive history. **AuraEar** explores a mixed-initiative HCI + wearable AI paradigm:
- **World-facing sensing**: Zero-shot ambient soundscape recognition (CLAP) + environmental sensors (lighting, weather, schedule).
- **User-facing sensing**: Natural language voice feedback (Whisper / SenseVoice + LLM structured reward) + physiological arousal signals (Apple Watch heart rate).
- **Online adaptation**: Transparent Contextual Bandit (`LinUCB`) that learns personal scene-to-music preferences from every implicit skip and explicit comment.
- **Mixed-initiative UI**: Seamless automatic radio mode paired with a manual scene-card deck for instant user override and custom scene bindings.

## Roadmap

- [ ] **V0.1 — Software Full-Stack Prototype**: CLAP ambient scene detection + Whisper/LLM voice feedback + FastAPI WebSocket backend + immersive Web UI with manual scene cards.
- [ ] **V0.2 — Multimodal Context & Online Learning**: Open-Meteo weather, schedule context, Apple Watch HR bridge, `LinUCB` Contextual Bandit with offline convergence evaluation, optional AI DJ transitions.
- [ ] **V1.0 — Wearable Hardware & Pilot User Study**: ESP32-S3 + INMP441 (I2S mic) + BH1750 (ambient light) clip-on module + within-subject HCI pilot study + 4-page technical report.

## Repository Structure

```text
AuraEar/
├── src/auraear/
│   ├── audio/        # Ambient scene classification (CLAP) & voice feedback (ASR + LLM)
│   ├── context/      # Multimodal context vector fusion (scene, lux, weather, HR, time)
│   ├── recommender/  # Rule baseline & Contextual Bandit (LinUCB)
│   └── api/          # FastAPI + WebSocket real-time streaming backend
├── web/              # Next.js / React + Tailwind mixed-initiative frontend
├── hardware/         # ESP32-S3 + INMP441 + BH1750 firmware & 3D enclosure
├── experiments/      # Offline bandit simulations & HCI pilot study analysis
└── docs/             # Architecture notes & technical report
```

## Quickstart

Requires [`uv`](https://docs.astral.sh/uv/) (Python 3.12 managed automatically).

```bash
uv sync
uv run auraear
```
