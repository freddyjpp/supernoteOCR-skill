# First-run setup interview

Follow this guide when `<skill_dir>/config.md` is missing or still contains unfilled placeholders. The goal: interview the user about their setup, then write a complete `config.md`. Do **not** sync any notes until the config exists and the user has confirmed it.

Principles:

- **One question at a time.** Don't dump a questionnaire on the user.
- **Scan before asking.** Whenever a question is about something on disk, look first and ask with what you found ("I see these subfolders: … — is that right?") instead of asking cold.
- **Verify every path** the user gives (`ls` it). If it doesn't exist or contains no `.note` files where it should, say so and re-ask.
- **Offer defaults.** Most users accept a sensible suggestion faster than they produce an answer from scratch.

## The questions

1. **Source folder.** Ask where `.note` files from the Supernote land on this computer. Any sync method works — a Google Drive or Dropbox sync folder, the Supernote Partner app's folder, or a folder they copy files into by USB. Verify the path exists and contains `.note` files (recursively); read a few filenames back as confirmation.

2. **Source organization.** Scan the folder's subfolders. Report what you found — each subfolder with its `.note` count, and whether the filenames match the Supernote daily pattern `YYYYMMDD_HHMMSS.note`. Propose a routing table (daily-named folders → daily notes; everything else → topic notes) and ask the user to confirm or adjust each row. Files may also sit at the root — that's a row too.

3. **Notes destination.** Ask where their markdown notes live (an Obsidian vault or any folder of markdown files). Verify it exists.

4. **App and link style.** Ask which app reads these notes (Obsidian, Logseq, plain files/editor, something else). Obsidian → suggest `wikilink`; anything else → suggest `markdown` links. Then ask whether the notes folder has an instructions file an agent should honor (look for `CLAUDE.md`, `AGENTS.md` or similar in the notes folder and offer what you find; "none" is a fine answer).

5. **Daily notes.** Ask whether they keep daily notes. If yes: figure out the path pattern together — look at their notes folder for an existing daily-note hierarchy and propose the pattern (e.g. `Journal/{YYYY}/{MM}/{YYYY-MM-DD}.md`); ask about a template file (offer any you find); ask which heading in the daily note synced entries should be appended under (suggest `## Journal`); ask how the entry timestamp should look (suggest an italic `*HH:MM*` line). If no: daily-dated Supernote files will be treated as regular topic notes named by date.

6. **Named notes.** Ask where new topic notes should go by default (suggest an inbox-like folder if one exists). Then, from the folders actually present, propose classifications: **append-ok** folders (a topic note matching an existing note there means "append to it") and **ask-first** folders (refined/permanent notes the skill must never modify without asking).

7. **PDF archive.** Ask whether they want a PDF of the original handwriting archived alongside each transcription (recommended: yes — links to the original page images from every synced note). If yes: where should PDFs go (suggest an attachments folder inside the notes folder), what link prefix resolves from inside their app, and confirm the default subpaths — `daily/{YYYY}/{MM}` for daily notes, `named` for the rest — or let them customize.

8. **Languages.** Ask what language(s) they write in on the Supernote. Used as a transcription prior, never for translation.

9. **Never touch.** Ask what the skill must never modify. Offer sensible defaults based on the app: `.obsidian/` and `templates/` for Obsidian, `logseq/` for Logseq, plus anything the user names.

10. **Custom instructions.** Ask whether there are any special rules for how their notes should be handled — routing quirks ("meeting notes go to Work/"), formatting preferences ("tag every synced note with #supernote"), anything else. Record them verbatim in the config's Custom instructions section. This is especially valuable for users who don't keep an instructions file in their notes folder.

## Writing the config

Write the answers to `<skill_dir>/config.md` using the template below. Show the finished file to the user and get an explicit OK. Tell them:

- `config.md` is theirs to hand-edit anytime.
- Deleting it re-triggers this interview.
- It is gitignored — it never leaves their machine, even if they publish or update the skill via git.

Then offer a **dry run** as the first sync.

## config.md template

```markdown
# supernote-sync configuration

## Source
- **Note folder:** /absolute/path/to/Supernote/Note
- **Routing table:**

  | Subfolder | Contains | Route to |
  |---|---|---|
  | (root) | user-named topic notes | search notes folder, else default destination |
  | daily/ | daily journal entries | daily note |

## Destination
- **Notes folder:** /absolute/path/to/notes
- **App:** obsidian | logseq | plain markdown | other: <name>
- **Link style:** wikilink | markdown
- **Instructions file:** <path or "none">

## Daily notes
- **Enabled:** yes | no
- **Path pattern:** Journal/{YYYY}/{MM}/{YYYY-MM-DD}.md
- **Template:** <path or "none">
- **Entry heading:** ## Journal
- **Entry timestamp:** *HH:MM*

## Named notes
- **Default destination:** Inbox/
- **Append-ok folders:** <comma-separated folders, or "none">
- **Ask-first folders:** <comma-separated folders, or "none">

## PDF archive
- **Enabled:** yes | no
- **Archive root:** /absolute/path
- **Link prefix:** <prefix as links resolve inside the app>
- **Daily PDF subpath:** daily/{YYYY}/{MM}
- **Named PDF subpath:** named

## OCR
- **Languages:** English

## Never touch
- .obsidian/
- templates/

## Custom instructions
- <freeform rules, one per line, or "none">
```

Path-pattern placeholders: `{YYYY}` (4-digit year), `{MM}` (2-digit month), `{DD}` (2-digit day), `{YYYY-MM-DD}` (ISO date), `{MonthName}` (full English month name, e.g. `May`).

## Reconfiguring later

When the user asks to change part of their setup ("my notes moved", "stop archiving PDFs"), edit the relevant `config.md` lines in place and confirm the diff — don't re-run the whole interview unless they ask for a fresh start.
