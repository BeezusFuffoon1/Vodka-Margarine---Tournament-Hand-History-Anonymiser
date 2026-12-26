# Vodka Margarine — PokerStars Tournament Hand History Anonymiser
*Created by Beezus Fuffoon

A lightweight, standalone desktop utility for scrubbing personal and identifiable details from PokerStars tournament `.txt` hand histories before sharing them for coaching, study groups, or forum reviews.

* **Zero external dependencies:** Built purely with Python's standard library (`tkinter`).
* **Single-file app:** Runs standalone out of the box—no installation or extra asset folders required.
* **Non-destructive:** Never overwrites original hand histories and includes built-in timestamped backups.

---

## Quick-Start Mini Tutorial

### 1. Launch the App
* Make sure **Python 3.10+** is installed on Windows.
* Double-click **`Vodka Margarine - Tourney Hand History Anonymiser.pyw`** to open the app.
* On first launch, you'll get a one-time prompt offering to back up your existing `HandHistory` folder before making any changes.

### 2. Choose What to Anonymise
Toggle any combination of the three checkboxes under **FIELDS TO ANONYMISE**:
* **Player screen names:** Replaces your screen name with `Hero` and opponents with `Villain1`, `Villain2`, etc.
* **IDs:** Replaces Tournament IDs (`#900000001`), Table IDs, Hand IDs (`#100000001`), and matching tournament numbers inside filenames.
* **Dates & timestamps:** Shifts all timestamps to a running clock starting at `2020/01/01 00:00:00` while preserving exact time intervals between hands.

> **Tip:** Watch the **Live Preview** pane as you toggle checkboxes—switch between **Screenshots** (visual Notepad mockup) and **System Text** (color-coded diff: green = scrubbed, red = unredacted) to verify the output filename and formatting before saving.

### 3. Choose Where to Save
Under **OUTPUT DESTINATION (EITHER OR BOTH)**:
* **Same folder with `' - Redacted - ...'` suffix:** Saves alongside your original file (e.g., `Transcript for tournament #900000001... - Redacted - Names, ID's, Dates.txt`).
* **Inside `redacted/` subfolder:** Saves a clean copy into a `redacted/` subfolder inside your `HandHistory` directory.
* **If exists:** Choose whether to **Ask once**, **Auto-number `(2)`**, or **Ask each** if a target file already exists.

### 4. Anonymise Your Hand Histories
* **Single or multiple files:** Click **Select File(s) to Anonymise...** (automatically opens your PokerStars `HandHistory` folder), select one or more `.txt` files, and click **Open**.
* **Entire folder:** Click **Bulk Anonymise Folder...** to scrub every unredacted `.txt` transcript in a folder at once.

---

## Supported Games & Formats
* Supports PokerStars tournament transcripts across **Hold'em, Omaha, Stud, Razz, and HORSE** (automatically detects `Hero` in both flop and stud games).
* Automatically detects regional PokerStars folders (`PokerStars`, `PokerStars.DE`, `PokerStars.EU`, `PokerStars.UK`, etc.).
* Saves your preferences locally in a `.cfg` file next to the script.

---

## License & Disclaimer
Released under the [MIT License](LICENSE) by **Beezus Fuffoon**.  
*Independent, community-made utility — not affiliated with or endorsed by PokerStars.*

