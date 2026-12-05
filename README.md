# QR Code and Barcode Generator (Improved Fork)

This is a fork of [AlbinMath/QR-Code-and-Barcode-Generator](https://github.com/AlbinMath/QR-Code-and-Barcode-Generator), extended for the final BAN 701 project (GitHub Repository Improvement Project) by **Marc Malaspino**.

## Original Project

The original is a small Python/Tkinter desktop app that generates QR codes and Code 128 barcodes from text or URLs and saves them as PNG files. The user picks a code type, enters the text, chooses a save folder and file name, optionally sets a size, and clicks Generate. The whole app was a single script (`qr_code_and_Barcode_generator.py`) with the generation logic mixed into the GUI code.

## Improvements

### 1. Refactor and automated tests (PR #1)
- Moved QR and barcode generation into a new file, `generator.py`, which has no Tkinter code and can be tested without opening a window.
- The GUI script now calls those functions and keeps its startup code behind an `if __name__ == "__main__":` guard.
- Added `requirements.txt` and a `pytest` test suite in the `tests` folder.

### 2. Input validation and bug fixes (PR #2)
- A code type must be selected. Previously, clicking Generate with no type did nothing and showed no message.
- The size field is validated as a whole number from 1 to 40 (blank uses the default of 10). Previously, a value like `5000` froze the app, and it is now rejected with a message.
- Text can't be empty, the folder must exist, and file names can't contain slashes.
- Existing files are no longer overwritten silently. The GUI asks for confirmation, and the generator refuses unless overwriting is explicitly allowed.
- Fixed barcodes being saved as `name.png.png` (the library adds `.png` itself, so the returned path was also wrong).
- The size label now describes what the field controls (pixels per QR square), and Clear All now resets the code type dropdown.

### 3. Batch generation (PR #3)
- A new **Batch** button reads a text file with one entry per line and generates a code for each, using the selected code type and (for QR codes) size.
- Files are named automatically (`code_001.png`, `code_002.png`, ...). The file name field is ignored in batch mode.
- Batches are limited to 100 entries. Type, folder, and size are checked once up front.
- Invalid entries and files that already exist are skipped, never overwritten, and the result window reports how many were created and skipped, with reasons.
- `sample_entries.txt` is included as an example input.

## Differences from the Part 1 Proposal
- I added a small fix not in the proposal (Clear All resetting the dropdown), and fixed the barcode extension bug, which I found while testing.
- The proposal called the main file `app.py`. The actual file is `qr_code_and_Barcode_generator.py`. The original README also told users to run `python app.py`, which does not work, so the instructions below are corrected.


## Installation

Requires Python 3 with Tkinter.

```bash
 
cd QR-Code-and-Barcode-Generator
python -m pip install -r requirements.txt

(Optional but recommended) create a virtual environment first:
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
```

**Tkinter:** it ships with Python on Windows and macOS. On Linux it may be a separate package: `python3-tk` (Debian/Ubuntu) or `python3-tkinter` (Fedora). On an immutable Fedora-based system such as Bazzite (which was used for this project), I installed it with `rpm-ostree install python3-tkinter` and rebooted.

## Running

```bash
python qr_code_and_Barcode_generator.py
```

- **Single code:** choose a type, enter the text or URL, pick a folder with Browse, enter a file name, optionally set the QR square size (1 to 40, blank = 10), and click Generate.
- **Batch:** choose a type and a save folder, click Batch, and select a `.txt` file with one entry per line (see `sample_entries.txt`).

## Testing

Run the automated tests with:

```bash
python -m pytest -v
```

There are 24 tests covering QR and barcode creation, validation (empty text, missing folder, bad sizes including `5000`, slashes in file names), overwrite protection, and batch behavior (numbering, skipping existing files, size and entry limits).

**Manual testing** of the GUI covered: generating and scanning a QR code with a phone, generating a barcode, no code type selected, size `5000`, empty text, a nonexistent folder, the overwrite Yes/No prompt, Clear All, and batch runs of QR codes and barcodes (including re-running to confirm files are skipped).

## Known Limitations
- The GUI itself is not covered by automated tests, only `generator.py` is.
- Generation runs on the GUI thread, so a large batch (up to 100 entries) may briefly freeze the window.
- Barcodes are Code 128 only, and some text may not be encodable (the app reports an error).
- The size setting is pixels per QR square, not the QR version, and does not apply to barcodes.
- The overwrite check in single mode relies on file names, and batch mode skips existing files rather than asking.
- Batch input files are read as UTF-8 text.

## Use of Generative AI
I used Claude as an assistant for planning and coding. It helped me understand the original code, shape the proposal, walk through the Git/GitHub workflow, and draft the improvement features/files. I typed, ran, and tested everything myself in VS Code: I reproduced the original bugs (including the freeze at size `5000`), tested each feature by hand, ran the pytest suite, and made all commits, pull requests, and merges. I checked AI output against the real code and results, and corrected it where it was wrong - mainly with testing result expectations.

## Reflection
The biggest lesson was how much easier the code became to improve once the logic was separated from the GUI. Before the refactor, the only way to check a bug was to launch the window and click around, and that is how I found the freeze. Afterward I could write a test for the same input in a few lines. The hardest parts were practical: getting Tkinter working on an immutable Linux system, and getting used to the pull request workflow (this is the largest GitHub project I've worked on). I used AI for assistance with drafts of code, tests, and concept explanations - it was extremely useful and made the project much more manageable than I expected for a repository I'd never seen before. This project has made me much more confident in my ability to handle projects using GitHub, and I know it will be beneficial to my career in Business Analytics.