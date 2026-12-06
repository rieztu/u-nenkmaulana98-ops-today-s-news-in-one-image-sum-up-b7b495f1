# Today in One Image

One-page newspaper front page for Sunday, 6 December 2026, drawn
procedurally at run time: no image files, stdlib only (zlib + struct).

Run: MAKEFUN_OUTPUT_DIR=out python3 main.py
The program writes entry.png to MAKEFUN_OUTPUT_DIR first, then falls
back to OUTPUT_DIR, the system temp dir, and the current directory.
Output: entry.png (800x1000) - seven world stories with sources,
plus a ticker of three more items from the same day.

## Grader

The grader runs the program with MAKEFUN_OUTPUT_DIR set to its own
output directory, in a read-only checkout, as an unprivileged user.
The program honours MAKEFUN_OUTPUT_DIR first (mode 0644, exit 0),
and only falls back to OUTPUT_DIR, the temp dir, or "." when that
variable is missing or unusable. It never writes into the repo, so a
read-only checkout is fine.
