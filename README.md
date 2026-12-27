# Vodka Margarine — PokerStars Tournament Hand History Anonymiser
*Created by **Beezus Fuffoon***

A lightweight, standalone desktop utility - although primarily to function alongside or within [fpdb-3 poker tracker](https://github.com/jejellyroll-fr/fpdb-3) - for scrubbing personal and identifiable details from PokerStars tournament `.txt` hand histories before sharing them for coaching, bug reports, study groups, or forum reviews.

* **fpdb-friendly output:** Preserves valid PokerStars hand history structure, chip counts, and relative timestamps so scrubbed transcripts remain clean and compatible for testing, replaying, and database imports.
* **Zero external dependencies:** Built purely with Python's standard library (`tkinter`).
* **Single-file app:** Runs standalone out of the box—no installation or extra asset folders required.
* **Non-destructive:** Never overwrites original hand histories and includes built-in timestamped backups.

---

<img width="902" height="867" alt="Vodka Margarine - Preview 1" src="https://github.com/user-attachments/assets/71882c57-0e43-400e-bf4f-238dbcfd1005" />

<img width="902" height="867" alt="Vodka Margarine - Preview 2" src="https://github.com/user-attachments/assets/a6f1ffda-9e80-44dd-a316-cb338ad6a132" />

<img width="902" height="867" alt="Vodka Margarine - Preview 3" src="https://github.com/user-attachments/assets/a5603449-76ea-47cb-8f51-eef444a36b89" />

## Quick-Start Mini Tutorial

### 1. Launch the App
* Make sure **Python 3.10+** is installed on Windows.
* Double-click **`Vodka Margarine - Tournament Hand History Anonymiser.pyw`** to open the app.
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

## Part of the fpdb Community Ecosystem

**Vodka Margarine** was built to complement and enhance the **[fpdb-3 (Free Poker Database)](https://github.com/jejellyroll-fr/fpdb-3) ecosystem—created and maintained by lead developer **[Jejellyroll](https://github.com/jejellyroll-fr) (core database and backend architecture), with **Beezus Fuffoon** jumping in to collaborate on UI/UX and companion tooling—with a view to potential integration into the main fpdb suite:

* **fpdb Hand Replayer Enhancements:** Auto-play controls and visual/UX refinements for reviewing tournament hands.
* **Tiramisu:** A portable dual-launcher and system build manager built to run, monitor, and compare development builds side-by-side against live user versions.
* **Obsidian Theme Picker:** A customization prototype for fpdb featuring selectable dark themes alongside custom table and room designs.

---

## License & Disclaimer
Released under the [MIT License](LICENSE.txt) by **Beezus Fuffoon**.  
*Independent, community-made utility — not affiliated with or endorsed by PokerStars.*
