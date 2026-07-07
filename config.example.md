# supernote-sync configuration (example)

<!-- This is a filled-in example for a fictional user, "Alex", who syncs via
     Google Drive into an Obsidian vault. Your real config is written to
     config.md by the first-run setup interview — or copy this file to
     config.md and edit it by hand. -->

## Source
- **Note folder:** /Users/alex/Library/CloudStorage/GoogleDrive-alex@example.com/My Drive/Supernote/Note
- **Routing table:**

  | Subfolder | Contains | Route to |
  |---|---|---|
  | (root) | user-named topic notes | search notes folder, else default destination |
  | daily/ | daily journal entries | daily note |
  | work/ | meeting and project notes | Work/ (ask when the target is unclear) |

## Destination
- **Notes folder:** /Users/alex/Documents/Notes
- **App:** obsidian
- **Link style:** wikilink
- **Instructions file:** none

## Daily notes
- **Enabled:** yes
- **Path pattern:** Journal/{YYYY}/{MM}/{YYYY-MM-DD}.md
- **Template:** templates/Daily.md
- **Entry heading:** ## Journal
- **Entry timestamp:** *HH:MM*

## Named notes
- **Default destination:** Inbox/
- **Append-ok folders:** Projects/, Inbox/
- **Ask-first folders:** Evergreen/

## PDF archive
- **Enabled:** yes
- **Archive root:** /Users/alex/Documents/Notes/Attachments/supernote-pdfs
- **Link prefix:** Attachments/supernote-pdfs
- **Daily PDF subpath:** daily/{YYYY}/{MM}
- **Named PDF subpath:** named

## OCR
- **Languages:** English

## Never touch
- .obsidian/
- templates/

## Custom instructions
- Tag every synced topic note with #supernote in the frontmatter tags.
- Notes mentioning "recipe" go to Cooking/ instead of Inbox/.
