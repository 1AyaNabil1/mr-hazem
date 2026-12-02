"""Worked example: a two-page explainer in the mr-hazem order.

Topic: why a cache shared by several threads needs a lock, and what the fix looks like.
Run it from this folder with a venv that has reportlab: `python example_explainer.py out.pdf`.
Copy it, keep the structure (summary, big idea and picture, example with numbers, not in scope,
how sure am I) and replace the content. It imports `pdfkit.py`, which sits beside it.
"""

import sys

from pdfkit import *  # noqa: F401,F403

OUT = sys.argv[1]


def idea_picture():
    d = Drawing(480, 150)
    label(d, 0, 138, "Three requests reach one service at the same moment", 10, NAVY, True)
    for i, y in enumerate([92, 62, 32]):
        box(d, 0, y, 90, 24, f"Request {i + 1}", BLUE_BG, NAVY, 8.8)
        arrow(d, 90, y + 12, 165, 62 + 12, GREY, 1.0)
    box(d, 165, 40, 130, 58, "The cache\n(one per process)", LIGHT, TEAL, 9.2, True)
    arrow(d, 295, 69, 345, 69, GREY, 1.0)
    box(d, 345, 40, 135, 58, "The slow load\n(download a file,\n10 seconds)", YELLOW_BG, LINE, 9)
    label(d, 230, 22, "Who goes to the slow load, and how many times?", 8.8, RED, True, "middle")
    return d


def before_after():
    d = Drawing(480, 190)
    box(d, 0, 8, 232, 172, "", RED_BG, RED)
    label(d, 116, 162, "Without a lock", 10, RED, True, "middle")
    steps = ["6 requests arrive together", "All 6 look: not in the cache", "6 downloads of the same file", "6 times the memory and the wait"]
    for i, t in enumerate(steps):
        y = 124 - i * 34
        box(d, 14, y, 204, 26, t, colors.white, RED if i >= 2 else LINE, 8.6)
        if i < 3:
            arrow(d, 116, y, 116, y - 8, GREY, 1.0)
    box(d, 248, 8, 232, 172, "", GREEN_BG, TEAL)
    label(d, 364, 162, "With a lock and one loader", 10, TEAL, True, "middle")
    steps = ["6 requests arrive together", "1 starts the download, 5 wait", "1 download, kept in the cache", "All 6 read the same copy"]
    for i, t in enumerate(steps):
        y = 124 - i * 34
        box(d, 262, y, 204, 26, t, colors.white, TEAL if i >= 1 else LINE, 8.6)
        if i < 3:
            arrow(d, 364, y, 364, y - 8, GREY, 1.0)
    return d


S = [
    Spacer(1, 0.4 * cm),
    P("A shared cache needs a lock", title),
    P("What goes wrong when many threads read and fill one cache", subtitle),
    table(
        [
            ["Topic", "Thread safety of an in-memory cache (an example topic, not a real project)"],
            ["Status", "<b>Explanation only.</b> No code changed."],
            ["Size", "A few lines of code; the hard part is knowing why they are needed"],
        ],
        [2.4 * cm, 14.2 * cm],
        header=False,
    ),
    Spacer(1, 0.3 * cm),
    callout("<b>The short version:</b> checking the cache and then filling it are two steps. If two threads do them at the same time, both see an empty cache and both do the slow work."),
    Spacer(1, 0.3 * cm),
    *bullets(
        [
            "The cache keeps a result so the next request does not repeat slow work.",
            "Without a rule, requests that arrive together all miss, and all repeat the work.",
            "The fix is small: one loader per key, everyone else waits for it.",
        ]
    ),
    P("Words used in this document", h2),
    table(
        [
            ["Cache", "A saved result, kept so it is not recomputed", "Thread", "One line of work running inside a process"],
            ["Lock", "A rule: only one thread may do this part at a time", "Miss", "The result is not in the cache yet"],
            ["Race", "The result depends on which thread is faster", "Loader", "The one thread that fills the cache"],
        ],
        [1.8 * cm, 6.5 * cm, 1.8 * cm, 6.5 * cm],
        header=False,
    ),
    P("1. The big idea: look, then fill, is two steps", h1),
    P("The picture is the whole story. Several requests reach the same cache at the same moment, and the slow load sits behind it."),
    idea_picture(),
    P("Three rules", h2),
    *bullets(
        [
            "<b>Look and fill must not be split.</b> Whoever finds the cache empty must be the only one who fills it.",
            "<b>Hold the lock briefly.</b> Only while reading or writing the cache, never during the 10-second download.",
            "<b>Failures are not saved.</b> If the load fails, the next request tries again.",
        ]
    ),
    P("2. One example with numbers", h1),
    P("Six requests ask for the same 80 MB file in the same second. The download takes 10 seconds."),
    before_after(),
    Spacer(1, 0.3 * cm),
    P("What this does NOT do", h2),
    *bullets(
        [
            "It does not make the download faster; the first request still waits 10 seconds.",
            "It does not share the cache between processes; each process has its own.",
            "It does not limit how big the cache grows.",
        ]
    ),
    P("How sure am I?", h2),
    table(
        [
            ["Checked by me", "Taken from the description, not re-checked"],
            ["&bull; The race exists when look and fill are separate steps.<br/>&bull; One loader per key removes the repeated work.", "&bull; The 10 seconds and the 80 MB are made-up numbers for the example."],
        ],
        [8.3 * cm, 8.3 * cm],
    ),
]

build_doc(OUT, S, "mr-hazem example: a shared cache needs a lock", "A shared cache needs a lock")
print("wrote", OUT)
