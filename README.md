# pasaweez/skills

Claude Code skills for software engineers. They work in Thai and English. `debrief` is Thai-first, with Buddhist-era dates, Thai fonts, and Thai document rules built in.

| Skill | What it does |
|---|---|
| `/pasaweez:debrief` | Turns a meeting recording, notes, photos or an Excalidraw board into a speaker-separated transcript and an essay-style article with pictures and diagrams that ends with open questions and action items (PDF). On request it also writes a bullet summary and ISO/IEC 29110 meeting minutes (รายงานการประชุม) as PDF and .docx. |
| `/pasaweez:agent-patterns` | Picks how many agents a task needs and how they work together: one agent, a verifier, lanes, best of N, a council, or reviewers. Claude reads only the steps of the pattern it picks. |
| `/pasaweez:prior-art` | Before you design or build: checks that you need it, then finds mature sources, local sources, and failures. Also sets the rules for research and quotes. |
| `/pasaweez:readme` | Writes or updates a project's README. It checks every claim against the code, and records light and dark pictures and a short GIF of the app with a script that stays in your repo. |

## Install

```text
/plugin marketplace add pasaweez/skills
/plugin install pasaweez@pasaweez
```

Before 0.4.0 the plugin was named `pasaweez-skills`. If you installed that name, first run `/plugin uninstall pasaweez-skills@pasaweez` and `/plugin marketplace update pasaweez`.

### What `/pasaweez:debrief` needs

Run `bash <plugin dir>/skills/debrief/scripts/doctor.sh`. It checks for each of these and prints the install command for anything missing.

- `ffmpeg`, `pandoc`, `uv`, `python3`, `whisper-cpp` (`brew install ffmpeg pandoc uv whisper-cpp`)
- the whisper `ggml-large-v3.bin` model and the `ggml-silero-v5.1.2.bin` VAD model in `~/.cache/whisper.cpp/`
- Google Chrome, or Playwright's `chromium-headless-shell`, for PDF export
- **Optional, for recordings without captions:** a Hugging Face token (`hf auth login`) with the [pyannote/speaker-diarization-3.1](https://huggingface.co/pyannote/speaker-diarization-3.1) terms accepted
- **Optional:** the `diagram-design` skill for nicer redrawn flows. Without it, diagrams are drawn in Mermaid.

Tested on macOS with Apple Silicon. Linux should work but is untested. Recordings never leave your machine.

### What `/pasaweez:readme` needs

The pictures and the clip need Node.js, `ffmpeg`, and Playwright. The text needs none of them.

## How `/pasaweez:debrief` works

```
/pasaweez:debrief path/to/recording.mp4
```

1. Copies the inputs into `<output_dir>/<DDMMYYYYNN> <topic>/record/`.
2. Transcribes the audio locally with whisper.cpp large-v3.
3. Identifies speakers from the meeting captions, or with pyannote when there are none.
4. Corrects the transcript with parallel subagents, using your project's people list and glossary.
5. **Stops once** and asks you, one question at a time, who the speakers are, how names are spelled and what the topic is. Unclear words come as one table you can accept in a single reply.
6. Writes `_article.md`. A separate verifier subagent checks every sentence against the transcript, round after round, until it finds nothing.
7. Exports the article to PDF. Add `outputs: article, summary, minutes` in `.debrief/debrief.md` to also get the bullet summary and the minutes (PDF and .docx).

Settings for each project live in `.debrief/` at the project root: `debrief.md`, `people.md`, `glossary.md` and optional `templates/`. They are created on the first run. Re-running on a meeting folder resumes from where it stopped.

## Credits

- The checkpoint questions follow the approach of [Matt Pocock's grilling skill](https://github.com/mattpocock/skills) (MIT).
- Minutes content follows ISO/IEC 29110-5-1-2 (Meeting Record).
- The article ends with action items that each have an owner and a due date, as in [Atlassian's meeting notes guidance](https://www.atlassian.com/software/confluence/templates/meeting-notes): "Assigning a specific person and a due date to each task keeps work moving forward."

## License

MIT
