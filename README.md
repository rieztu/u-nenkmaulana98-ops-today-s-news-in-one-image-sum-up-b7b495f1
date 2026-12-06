# Today in One Image

One-page newspaper front page for Sunday, 6 December 2026, drawn
procedurally at run time: no image files, stdlib only (zlib + struct).

Run: MAKEFUN_OUTPUT_DIR=out python3 main.py
The program writes entry.png to MAKEFUN_OUTPUT_DIR first, then falls
back to OUTPUT_DIR, the system temp dir, and the current directory.
Output: entry.png (800x1000) - seven world stories with sources,
plus a ticker of three more items from the same day.
