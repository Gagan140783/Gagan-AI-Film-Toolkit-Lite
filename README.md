# Gagan AI Film Toolkit Lite

A single-file, offline shot timer and Unicode subtitle editor for filmmakers. Use it to plan the duration of cuts before recording dialogue or laying out an edit.

## Quick start

Open index.html in a modern browser. The complete app source is in this file. No build, API key, login or network connection is required.

1. Try Export SRT on the sample. The first line begins at 00:00:02,000 because shot 1 is silent.
2. Click New and edit the title. Use + Shot to add a row. Enter seconds and one subtitle per shot. Leave the text empty to preserve silent time.
3. Use the up arrow to move a shot earlier. Use × to remove it.
4. Choose Save for an editable .lite.json file and Open to reload it. Check Downloads before leaving. There is no autosave.
5. Export SRT downloads a UTF-8 subtitle file. Enter Punjabi, Hindi, English or any other text manually. Keep a separate project for each language.

Lite accepts 1–500 shots, 0.001–3600 seconds per shot and up to 3000 characters per cue. Only Lite JSON is supported. Project files and subtitles contain plain text. Keep personal drafts out of public repositories.

## Development

The optional tests require Python, Playwright and Chromium. Run python test.py after installing Playwright and its Chromium browser. Set CHROME_PATH to override the browser binary. The checks cover timing, Unicode text, save and reload, invalid files, ordering, duration errors and viewport overflow at 360 and 1280 pixels.

For bug reports use fictional dialogue, a browser version, steps to reproduce and the expected and actual timings.

