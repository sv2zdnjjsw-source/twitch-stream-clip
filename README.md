# twitch-stream-clip

Settings and tools for making TikTok clips from Twitch/Kick/YouTube streams with the Creago GTA Clipper.

- `tools/`: clip rules (`CLIP_RULES.md`), the log of posted clips (`posted.txt`), look presets, and helper scripts (`shift_words.py`, `add_tags.py`, `vidiq_upload.sh`).
- `Creago Clips/<job>/`: each clip job's settings: `job.json`, `edl.json` (the cut), `look.json` and `looks/`, `clips/*.json`, `POST.md`.

Videos, audio, frames, transcripts, chat logs and logs are not saved here (see `.gitignore`); they stay on the working machine.
