# mr-hazem

**Explanations people actually read.** A Claude Code plugin that explains a plan, a pull
request, an issue or a design as a short PDF with pictures, in the order a good teacher
draws it on paper: the big idea first, then one picture, then one example with numbers.

The order is copied from how a senior engineer taught a whole system with a single
sketch: users, load balancer, pods, shared volume, then a few short rules.

## What you get

Ask Claude to explain something ("explain this PR", "what does this plan actually do")
and it writes a PDF of about seven pages:

1. **The short version.** One bold sentence, three bullets, a small glossary.
2. **Decisions early**, if it needs answers from you, each with its reason.
3. **The big idea as a picture**, then three short rules.
4. **One example with numbers**, as a before and after, a timeline or a flowchart.
5. **What it does not do.**
6. **How sure am I:** what was checked in the code, and what was taken from the
   description without checking.

It builds the PDF, renders every page to an image and looks at each one before it
hands the file over, so overlapping labels and half-empty pages get fixed first.

## Install

```text
/plugin marketplace add 1AyaNabil1/mr-hazem
/plugin install mr-hazem@mr-hazem
```

Then ask for an explanation, or run `/mr-hazem:mr-hazem` and name the topic.

Needs `python3` (the skill makes a throwaway virtual environment with `reportlab`) and
`pdftoppm` from poppler for the page check (`brew install poppler` or
`apt install poppler-utils`). Fonts: Arial on macOS and Windows, Liberation Sans or
DejaVu Sans on Linux.

## What is in the repository

| Path | What it is |
|---|---|
| `skills/mr-hazem/SKILL.md` | The skill: when to use it, the order, the writing rules, how to build and check |
| `skills/mr-hazem/pdfkit.py` | The PDF kit: A4 layout, embedded font, tables, callouts, box and arrow drawing |
| `skills/mr-hazem/example_explainer.py` | A two-page worked example to copy from |

## Make it your team's default

Add a line to your repository's `CLAUDE.md`, so everyone's Claude picks it up:

```markdown
When asked to explain a whole plan, PR, issue, design or service, use the `mr-hazem`
skill: a simple-text PDF with the big idea first, a picture, one example with numbers,
what it does not do, and an honest "how sure am I". Short questions still get short answers.
```

## Licence

MIT. See [LICENSE](LICENSE).
