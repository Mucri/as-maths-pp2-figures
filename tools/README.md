# Lesson build tools (9709 Paper 2, Canvas Lite)

Used by the daily lesson-update runs. Copy this folder to /home/claude/work, then:

- `lessons/lNN.py` holds one lesson's content (uses `builder.py`); `lessons/fig_lNN.py` draws its figures into `../p2-lessonNN-slug/`.
- `videos.py` holds the checked videos per lesson (`__VIDEOS__` placeholder is filled by `render.py`).
- `python3 render.py N ...` writes `out/<file>.html` and runs the format checks (ASCII, forbidden markup, balanced tags, 5 questions/answers, 2 misconception pairs, Key Terms only on last lesson of a topic, at most 3 videos).
- `python3 shots.py N ...` renders at 1000 px and 375 px (images from the local clone) and reports horizontal overflow.
- `pg.py PATTERN` finds coursebook text and its printed page from the running heads (needs `book.txt` = project doc text of the Porkess & Goldie PDF, and `markers.json`).
