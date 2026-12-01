# grade3
Grade 3 Assessments

# Assessment document generation guide

Use this guide when generating a new assessment file for Saanvi (grade 3). Follow it exactly so that files stay consistent across subjects and weeks.

## 1. Output format

- One **self-contained HTML file** (inline CSS and JavaScript, no external libraries or CDN links). It must open by double-clicking.
- No Jupyter notebooks. The user has asked for HTML only.
- Works at phone width (16px side gutter, no horizontal page scroll) and supports light and dark mode.

## 2. File naming

```
<yyyy>-<mon>-<dd>---<subject>--weekly-<n>.html
```

- `<yyyy>-<mon>-<dd>`: date in lower-case three-letter month, e.g. `2026-dec-02`.
- `<subject>`: lower-case subject, e.g. `science`.
- `<n>`: week number within the term.
- Example: `2026-dec-02---science--weekly-3.html`
- Save to `<grade>/<subject>/`, e.g. `grade3/science/`.

## 3. Page layout

- Header with student name and assessment title.
- Student name field (default: `Saanvi`).
- Tabs: one per chapter, plus **My Results**.
- Each chapter is one scrollable section. Questions are numbered `Q1, Q2, ...` in order. Passage and picture questions show their passage or picture above the question.
- Each chapter has a **Submit answers** button and a **Clear answers** button.
- Results panel after submit: score, percentage, encouragement message, ✔ / ✘ / ✎ per question, correct answer for wrong ones, and explanation for every question.

## 4. Question counts

- Minimum **35 questions per chapter**, arranged as:
  - **Part A (core, ~15–20 questions):** fill-in, single choice (MCQ), and short concept questions.
  - **Part B (~20 questions):** spelling, relationships between units/facts, matching, choose-all-that-apply, short and long answers, pictures, and paragraph reading.
- Add the Part B comment marker in the data (`/* ---- Part B ... ---- */`) so the section is easy to find later.

## 5. Question types

Every question is an object in the chapter's `questions` array with a `type` and a `q` (question text). Optional fields: `explain` (always required, shown after submit), `passage`, and `pic`.

| `type` | Required fields | Scoring |
|---|---|---|
| `mcq` | `options` (array), `answer` (one of the options) | Auto. One correct option. Used for single choice. |
| `multi` | `options`, `answers` (array, all correct options) | Auto. Must tick exactly the correct set. |
| `fill` | `accept` (array of accepted answers) | Auto. Case-insensitive, trimmed. Used for fill-in and **spelling** questions. |
| `match` | `pairs` (array of `[left, right]`), `rights` (shuffled list of right-hand values) | Auto. All pairs must be correct. |
| `short` | `keywords` (array) | Auto. Correct if the answer contains any keyword. |
| `long` | `model` (model answer text) | **Not scored.** Model answer shown after submit. Marked ✎. |

Rules:
- **Spelling questions** are `fill` questions. Ask for the word using a clear definition, e.g. "Spell the word for the amount a container can hold." and accept only the correct spelling (plus British/American variants where they exist, e.g. `litre`/`liter`).
- **Relationship questions** (units and facts), e.g. `1 hour = ___ minutes`, are `fill` questions. Accept both the numeral and the word form (`60`, `sixty`).
- **Picture questions** set `pic` to an inline SVG (use helpers such as `rulerSvg(cm)`) or an emoji wrapped in `<div class="emoji">`. Do not link external images.
- **Passage questions** set `passage` on the first question that uses it. Later questions with the same passage text do not repeat it, so give every question that uses the passage the same `passage` value.
- Accept answers in several correct forms where a child could reasonably write them.

## 6. Scoring and results

- Percentage = correct auto-scored questions ÷ auto-scored questions. Long answers are **excluded** from the total.
- Bands: ≥ 80% "Excellent work!", ≥ 50% "Good effort!", otherwise "Keep going!".
- Explanations are shown for all questions, correct or not.

## 7. Storage and history

- Save each submission to `localStorage` under a versioned key (e.g. `saanvi-science-results-v1`). Wrap every read and write in `try/catch` and show a warning if saving fails.
- Store per attempt: id, student, chapter, date, score, total, percentage, and every item (question, given answer, correct flag, correct answer, explanation).
- **My Results** tab shows: summary per chapter (attempts, best, latest), a table of all attempts with a View button, a **Download results (.json)** button, and a **Clear all results** button with a confirmation prompt.

## 8. Build checklist

Before handing over a new file:

1. Extract the `<script>` block and run `node --check` on it.
2. Check that every `mcq` answer is in `options`, every `multi` answer is in `options`, every `match` right-hand value is in `rights`, every `fill` has `accept`, every `short` has `keywords`, and every `long` has `model`.
3. Check the question count per chapter (at least 35) and that every question has `explain`.
4. Confirm the file name follows section 2.
5. Confirm no external URLs (`http`/`https`) are referenced in the file.
6. Note in the reply which checks were run and that the page was **not** tested in a browser, unless it was.

## 9. Content rules

- Use the curriculum topics for the chapter. Keep language simple for a grade 3 child.
- Use only facts that are correct for the grade 3 syllabus. Do not include content that is not in the chapter.
- Keep explanations to one or two short sentences.
- Do not record or send any results outside the browser. Results stay on the device unless the user downloads them.

