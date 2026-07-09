# supernote-sync

An [Agent Skill](https://code.claude.com/docs/en/skills) that turns handwritten [Supernote](https://supernote.com) `.note` files into transcribed markdown in your notes system: an Obsidian vault, a Logseq graph, or any folder of markdown files.

Your AI agent reads the handwriting itself (vision transcription, not classical OCR). Daily journal entries go into your daily notes, topic notes go into your inbox or an existing note on the same subject, and a PDF of the original handwriting is archived next to every transcription.

## How it works

1. **Detect.** New or changed `.note` files in your local Supernote sync folder are found by content hash. A state file remembers what has been processed.
2. **Convert.** Each note is rendered to page images and a PDF using [supernotelib](https://github.com/jya-dev/supernote-tool).
3. **Transcribe.** The agent reads the page images and writes markdown in whatever language you wrote, marking uncertain readings `[like this?]`.
4. **Place.** The transcription lands in your notes per your configuration, wrapped in invisible HTML markers so re-runs update cleanly instead of duplicating.

Your edits always win. Every entry the skill writes is recorded with a content hash, so if you've edited a synced entry, it notices and leaves your version alone. New transcriptions of changed source notes are saved as conflict files for you to merge by hand. The skill also backs up every file it's about to modify, and it never deletes anything.

## Requirements

- An AI coding agent that supports Agent Skills and has vision, since it reads the handwriting from images. [Claude Code](https://claude.com/product/claude-code) works out of the box; any skills-compatible agent with vision should too.
- Python 3.10+
- [supernotelib](https://pypi.org/project/supernotelib/): `pip install supernotelib`
- A folder on your computer where `.note` files appear, such as a Google Drive or Dropbox sync folder, or anywhere you copy them to.

## Install

Clone (or copy) this repository into your agent's skills directory. For Claude Code:

```bash
git clone https://github.com/freddyjpp/supernoteOCR-skill.git ~/.claude/skills/supernote-sync
```

## First run

Ask your agent to sync:

> sync my supernote notes

On the first run there's no configuration yet, so the skill interviews you instead of syncing: where your `.note` files land, where your notes live, which app you use, how daily notes are organized, what it must never touch, and any custom rules you want honored. Your answers are written to `config.md`, a plain markdown file you can edit by hand anytime. It's gitignored and never leaves your machine.

The interview ends by offering a dry run: a full preview of what would be written where, including the complete transcriptions, without writing anything. That lets you check the transcription quality before anything lands in your notes.

## Usage

| You say | It does |
|---|---|
| "sync my supernote" | full sync of new/changed notes |
| "dry run the supernote sync" | preview; nothing is written |
| "reprocess `<file>.note`" | force one note through again |
| "my notes folder moved" / "change my supernote setup" | updates `config.md` in place |

See [config.example.md](config.example.md) for what a finished configuration looks like.

## Safety model

- It never deletes anything from your notes.
- It never overwrites your edits. Each entry it writes is hashed; if the hash no longer matches, your version stays and the new transcription becomes a separate conflict file.
- Before modifying an existing file it makes a backup. The last 20 runs are kept inside the skill folder.
- When routing is ambiguous, it asks instead of guessing.
- State lives in `state/processed.json` inside the skill folder. If it's ever lost, the next run rebuilds safely, because the markers already in your notes prevent duplicates.

## Troubleshooting

- **"supernote-tool not found":** `pip install supernotelib` (the package provides the `supernote-tool` CLI).
- **Everything reprocesses after moving the skill folder:** expected if `state/` didn't move with it. The run is safe and mostly no-ops.
- **You want to redo the interview:** delete `config.md` and ask for a sync.
- **A conflict file appeared:** you edited a synced entry and the source note changed too. Merge what you want, then delete the conflict file. The skill won't touch your edited version.

## License

[MIT](LICENSE)
