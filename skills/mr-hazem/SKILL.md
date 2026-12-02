---
name: mr-hazem
description: Explain a topic, plan, pull request, design, bug or issue as a simple-text PDF in Mr. Hazem's teaching order — the big idea first, his picture redrawn as boxes and arrows, one concrete example with numbers, what it does NOT do, and an honest "how sure am I". Use it when someone asks "explain this plan / PR / issue / design / service", "what does this PR or plan actually do", or wants something to read, learn from or send to a manager. Trigger on intent, not on the word "PDF". A quick "what does this line do" or any short factual question still gets a short chat answer; this is for explanations worth a document.
---

# mr-hazem: explain it the way Mr. Hazem does

Mr. Hazem explained a system with one picture on paper: users, then DNS, then the
load balancer, then the pods and the shared volume, then a few short rules, then the
tenant side. Nobody had to read a wall of text. This skill turns any explanation into
that shape and delivers it as a PDF that is easy to read, with diagrams.

## When to use it

- "Explain this plan / PR / issue / design / service / bug."
- "What does this actually do?" about anything larger than a function.
- Someone is learning an area and wants to understand it, not just finish the task.
- Writing for a reader who does not know the code (a manager, a new teammate).

Do not use it for a one-line answer, for a code review, or when the user asked for a
different format. Say in the chat reply where the PDF is, and keep that reply short.

## The order (Mr. Hazem's way)

1. **Page 1: the short version.** Title, a small table (status, size, source), one bold
   sentence that says what this is, three bullets, and a compact glossary of the terms
   the reader will meet (four rows of two pairs). Say plainly when nothing was changed
   and what you are waiting for.
2. **Decisions or questions early** (page 2), when you need answers: a table with the
   question, what each option means, and your answer with the reason, backed by code you
   actually read.
3. **The big idea before any detail**, redrawn as a picture (boxes and arrows), then
   three short rules. The picture first, the rules after.
4. **One concrete example with numbers per problem**: six requests make six downloads,
   with the fix they make one. Use a before and after pair, a timeline for races, a
   flowchart for logic.
5. **What this does NOT do.** A short list. It stops the reader assuming too much.
6. **How sure am I.** Two columns: *checked by me today* (against the code, with what you
   ran) and *taken from the plan or the description, not re-checked*. Honest, never padded.

## Writing rules

- Short sentences, plain words. Define a term the first time it appears.
- No shorthand codes for tasks or decisions ("D2", "B3", "Job B"); say the thing in
  words. Pull request and issue numbers are fine.
- Check facts in the code first. Never copy a claim from a plan or a PR description as
  checked when you only read it; put it in the "taken from" column.
- Use the project's own names for things: its services, its files, its vocabulary.
- No arrows or symbols the font cannot draw. Draw arrows as shapes (the kit does).
- About seven pages, A4. Every page full; no page with only two lines on it.

## How to build it

`<skill>` below is the folder this SKILL.md is in.

1. Make a throwaway venv and install the one dependency:
   `python3 -m venv <scratch>/pdfvenv && <scratch>/pdfvenv/bin/pip install reportlab`.
   You need `pdftoppm` (poppler) for the check below: `brew install poppler` or
   `apt install poppler-utils`.
2. Copy `<skill>/pdfkit.py` next to a new script, and start the script from
   `<skill>/example_explainer.py`, a finished two-page example (a real explainer runs to about seven). The kit gives you
   `P`, `bullets`, `table`, `callout`, `code` and the drawing helpers `box`, `arrow`,
   `label`, `diamond`, `cross`, plus `build_doc(out, story, footer, title)`. It embeds
   Arial on macOS and Windows, and Liberation Sans or DejaVu Sans on Linux.
3. Build: `<scratch>/pdfvenv/bin/python your_script.py <out>.pdf`.
4. **Look at every page.** `pdftoppm -r 60 -png <out>.pdf <scratch>/page`, then open each
   PNG. The mistakes that came up every time: a label drawn over an arrow, a note on the
   wrong box of a flowchart, a half-empty page, a table split across pages, text running
   outside a box. Fix them and rebuild. Do not send a PDF you have not looked at.
5. **Save and say where.** Name the file clearly (`<Topic> explained - <the question it
   answers> (<date>).pdf`) and save it in `~/Downloads/`, and in any notes folder the user
   keeps for this. Do not add the PDF to the repository being explained, and do not touch
   the PR or the issue it explains; an explanation is for the reader, not for the history.

## The closing chat reply

Three or four short lines: where the PDF is, the answer to anything you asked for (the
decisions, in one line each), and what you did not check. Do not repeat the PDF.
