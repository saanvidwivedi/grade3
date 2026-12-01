# grade3
Grade 3 Assessments

# Assessment document generation guide

Use this guide when generating a new assessment file for Saanvi (grade 3). Follow it exactly so that files stay consistent across subjects and weeks. The reference implementation is `grade3/science/2026-dec-02---science--weekly-3.html`. When this guide and that file disagree, this guide wins and the file should be updated.

## 1. Output format

- One **self-contained HTML file**: inline CSS and inline JavaScript, no frameworks, no CDN links, no external fonts or images. It must open by double-clicking.
- No Jupyter notebooks. The user has asked for HTML only.
- Layout works at phone width: 16px side gutter (12px under 480px), no horizontal page scroll. Wide tables go in a horizontally scrollable wrapper.
- Light and dark mode: colours are CSS variables on `:root`, redefined under `@media (prefers-color-scheme: dark)` and `:root[data-theme="dark"]`.
- Use only plain ASCII-safe text for identifiers. Emoji are allowed in content (e.g. ⚖️, 🔔) but not in code identifiers.

## 2. File naming and location

```
<yyyy>-<mon>-<dd>---<subject>--weekly-<n>.html
```

- `<yyyy>-<mon>-<dd>`: date the assessment is generated, lower-case three-letter month, e.g. `2026-dec-02`.
- `<subject>`: lower-case subject, e.g. `science`.
- `<n>`: week number within the term.
- Example: `2026-dec-02---science--weekly-3.html`
- Save to `<grade>/<subject>/`, e.g. `grade3/science/`.
- Do **not** use descriptive names such as `Saanvi_Grade3_Science_Assessment.html`. The user renames files to this pattern and expects it to be followed.
- Never rename or delete a file the user has already renamed or edited. If a new file is needed, create a new one.

### 2.1 New-file checklist (values to change every time)
When copying the reference file for a new subject or week, change these and nothing else in the logic:

| Where | What to set |
|---|---|
| `<title>` and `<h1>` | Subject and assessment name (the student name part is handled by 3.3) |
| `ASSESSMENT_ID` | The new file name without `.html`, e.g. `2026-dec-09---maths--weekly-4` |
| `STORE_KEY` | `<student>-<subject>-results-v1`, e.g. `saanvi-maths-results-v1` |
| `DRAFT_PREFIX` | `<student>-<subject>-draft-v1-`, e.g. `saanvi-maths-draft-v1-` |
| `CHAPTERS` | Chapter keys (`ch7`, `ch8`, …), titles and questions. Chapter keys must match the tab `data-view` values and the `<section id="view-…">` ids |
| Download file name | `<student>-<subject>-results-<yyyy-mm-dd>.json` |
| Header / tab title | Use the subject name |

- Keys must include the subject. The science file uses `saanvi-science-…`; reusing those keys in another subject would mix their results and drafts.
- Do not change the logic sections (3.3, 6, 8.1, 9) when adapting the file. If a bug is fixed in one file, fix the spec and the reference file too.

## 3. Page structure

### 3.1 Header
- `<h1>Grade 3 Science Assessment – <span id="header-name">Saanvi</span></h1>`.
- The `<span id="header-name">` must update when the student name changes (see 3.3). The `<title>` must also update.

### 3.2 Student name
- A text input with `id="name"` and default value `Saanvi`.
- Blank name displays as `Student` in the header and in saved results.

### 3.3 Name sync (required)
```js
function updateNameDisplay() {
  const name = $("name").value.trim() || "Student";
  $("header-name").textContent = name;
  document.title = `${name} – Grade 3 Science Assessment`;
}
$("name").addEventListener("input", updateNameDisplay);
updateNameDisplay();
```
Do not hard-code the name anywhere except the default value of the input and the initial header span.

### 3.4 Tabs
- A sticky top bar (`<nav class="topbar">`, `position: sticky; top: 0`) stays visible while scrolling. It contains, in this order: one tab button per chapter (`data-view="ch7"`, `data-view="ch8"`, …), **My Results** (`data-view="history"`), **Save progress** (`id="save-all"`), and a status line (`id="topbar-status"`).
- The top bar must not be inside any element with `overflow: hidden`, otherwise sticky positioning breaks.
- Each chapter is a `<section id="view-<key>">`. Only one view is visible at a time (`hidden` class).

### 3.5 Chapter view (in this order)
1. Chapter title and instructions.
2. Questions `Q1 … Qn`, numbered in array order. Passage and picture blocks appear above the question they belong to.
3. **Date and time of this attempt** — `<input type="datetime-local" id="<key>-when">`, pre-filled with the current local time when the page loads (see 6.1).
4. Button row:
   - **Submit answers** (`data-submit="<key>"`)
   - **Clear answers** (`data-reset="<key>"`)
   - status text `<span id="<key>-draft-status" aria-live="polite">`
   - Save progress is **not** here; it is in the top bar (3.4).
5. Result panel `<div id="<key>-result">` (empty until submit).

### 3.6 My Results view
- Summary table per chapter: attempts, best %, latest score.
- Table of all attempts (newest first): date & time entered, student, chapter, score, View button.
- Attempt detail card (`id="detail-card"`) opened by View.
- Buttons: **Download results (.json)** (all attempts in this browser) and **Clear all results** (with a confirmation prompt).
- **Import results file** (`<input type="file" id="import-file" accept=".json">`) with a status line (`id="import-status"`). Used on the parent's computer to view results saved on the child's computer (see 8.1).

## 4. Question counts and parts

- Minimum **35 questions per chapter**, arranged as:
  - **Part A (core, ~15–20 questions):** fill-in, single choice (MCQ), and concept questions on the chapter's main ideas.
  - **Part B (~20 questions):** spelling, relationships between units and facts, matching, choose-all-that-apply, short and long answers, pictures, and paragraph reading.
- Mark the start of Part B with a comment in the data: `/* ---- Part B: ... ---- */`.
- The reference file currently has 55 questions per chapter (35 Part A and 20 Part B).

## 5. Question types

Each question is an object in the chapter's `questions` array:

| Field | Required | Meaning |
|---|---|---|
| `type` | yes | One of the six types below |
| `q` | yes | Question text |
| `explain` | yes, for every type including `long` | Shown after submit for every question |
| `passage` | optional | Passage text; shown once above the first question that has it |
| `pic` | optional | HTML for a picture shown above the question (inline SVG or emoji `<div>`) |

| `type` | Required fields | Input control | Scoring |
|---|---|---|---|
| `mcq` | `options`, `answer` (one of `options`) | radio buttons | Auto. Single correct option. |
| `multi` | `options`, `answers` (all correct options) | checkboxes | Auto. The ticked set must equal `answers`. |
| `fill` | `accept` (accepted answers) | text box | Auto. Case-insensitive, trimmed. Used for fill-in, spelling, and unit relationships. |
| `match` | `pairs` (`[left, right]` list), `rights` (right-hand values in a different order) | one select per left item | Auto. Every pair must be correct. |
| `short` | `keywords` | text area (2 rows) | Auto. Correct if the answer contains any keyword (case-insensitive). |
| `long` | `model` (model answer text) | text area (5 rows) | **Not scored.** Marked ✎. Model answer shown after submit. |

### 5.1 Writing rules by type
- **Spelling** (`fill`): ask with a clear definition, e.g. "Spell the word for the amount a container can hold." Accept only the correct spelling, plus accepted variants (`litre`/`liter`).
- **Units and relationships** (`fill`): e.g. `1 hour = ___ minutes`. Accept numeral and word (`60`, `sixty`).
- **Single choice** (`mcq`): exactly one correct option; distractors must be clearly wrong for a grade 3 child.
- **Choose all** (`multi`): at least 3 options and 2 or more correct answers. Say "Choose all that apply" or "Tick all the correct answers" in the question text.
- **Matching** (`match`): 3 to 4 pairs. `rights` must contain every right-hand value, shuffled so it is not in pair order.
- **Short answer** (`short`): list 4 or more keywords that cover reasonable answers, e.g. `["everyone", "same", "fixed", "anywhere"]`. Make sure a keyword cannot be matched by accident in a wrong answer (avoid very short keywords such as `a` or `is`).
- **Long answer** (`long`): ask for an explanation or description. Give a `model` answer of 2 to 3 sentences.
- **Pictures** (`pic`):
  - Use an inline SVG from a helper function, or an emoji: `'<div class="emoji">⚖️</div>'`.
  - Do not link to external images. Do not use `http` or `https` URLs inside SVG (no `xmlns` attribute is needed in inline SVG).
  - Helpers already in the file: `rulerSvg(cm)` (ruler with a pencil of the given length) and `shadowSvg()` (light, box, and shadow).
  - Write new picture helpers as **function declarations** (see 9.1).
- **Passages** (`passage`): set the same passage string on every question that uses it, and put them next to each other in the array. The page shows the passage once.
- Accept answers in every correct form a child could reasonably write.

## 6. Date, time and progress

### 6.1 Date and time of attempt (required)
- Each chapter has a `datetime-local` input, pre-filled with the current local time (`localNowValue()` returns `YYYY-MM-DDTHH:MM`).
- Submit is blocked if this field is empty: `alert("Please enter the date and time before submitting.")` and focus the field.
- The value is stored as `enteredAt` in the attempt and shown in the result panel and in the My Results table as `YYYY-MM-DD HH:MM`.
- The date and time is not restored from a draft; it is set to the current time when the page loads.

### 6.2 Save progress (required)
- **Auto-save:** any `input` or `change` event inside a chapter view saves all answers for that chapter to `localStorage`. Ignore the date and time field.
- **Save progress** button (top bar, `id="save-all"`): saves **both** chapters immediately (`saveAllProgress()`) and shows "All progress saved at HH:MM. You can leave and come back later." in `#topbar-status`.
- Status text after auto-save: "Auto-saved at HH:MM".
- **Restore:** on page load, each chapter's draft is restored if present. The status text shows "Your saved progress from <date time> has been restored."
- Draft storage key: `saanvi-science-draft-v1-<chapterKey>`. Stored value: `{ "savedAt": ISO string, "answers": [ ...one entry per question... ] }`. Each entry is a string (mcq, fill, short, long), an array of strings (multi), or an array of strings in pair order (match).
- **Removal:** the draft is removed after a successful submit and when **Clear answers** is pressed.
- Wrap every `localStorage` read and write in `try/catch`. If saving fails, show "Could not save progress in this browser."

## 7. Scoring and results

- Percentage = correct auto-scored questions ÷ auto-scored questions (`total` = number of graded questions). Long answers are excluded from the total.
- Bands: ≥ 80% "Excellent work! 🌟", ≥ 50% "Good effort! Look at the red answers and try again.", otherwise "Keep going! Re-read the chapter with Mom or Dad and try again."
- Each result item shows:
  - ✔ (green) correct, ✘ (red) wrong, ✎ (blue) not scored
  - Your answer
  - Correct answer (only for wrong items), or Model answer (for long answers)
  - Explanation
- If any long answers are present, show the note "Long-answer questions (marked ✎) are not scored. Compare them with the model answer."
- Pass/fail text is never shown; the result is a score and feedback only.

## 8. Storage and history

- Results key: `saanvi-science-results-v1` (a versioned array in `localStorage`). Bump the version only if the stored structure changes, and then add a migration.
- Each attempt also stores `assessmentId` (the file name without `.html`, held in the constant `ASSESSMENT_ID`).
- Each attempt stores: `id` (Date.now), `student`, `chapter`, `chapterTitle`, `enteredAt`, `submittedAt` (ISO), `score`, `total`, `pct`, and `items`. Each item stores: `no`, `question`, `given`, `correct` (true/false), `ungraded` (true/false), `correctAnswer`, `explain`.
- Show a warning if saving the result fails: "Could not save this result in the browser. Use 'Download results' before closing."
- Old attempts without `enteredAt` must still display (fall back to `submittedAt`/`date`).
- **Download results (.json)** saves the full array as `saanvi-science-results-<yyyy-mm-dd>.json`.

### 8.1 Result files (required: results must leave the browser)
The browser's `localStorage` lives on one computer only, so each submit also creates a **result file** that can be committed to git and imported elsewhere.
- **On submit:** `saveAttemptFile(attempt)` runs directly inside the submit click. If `window.showSaveFilePicker` exists (Chromium-based browsers), it opens a save dialog so the file can go straight into the project's `results/` folder. Otherwise it downloads the file. If the save dialog is cancelled, the status line says so.
- **File name:** `<ASSESSMENT_ID>--<student>--<chapter>--<enteredAt with : and T replaced by ->.json`, e.g. `2026-dec-02---science--weekly-3--Saanvi--ch7--2026-12-02-09-30.json`.
- **File content:** `{ "format": "assessment-result", "version": 1, "assessmentId": "...", "attempts": [ attempt ] }`.
- **Suggested repo location:** `grade3/science/results/`. Commit and push these files with git; the assessment HTML file is not changed by results.
- **Import:** `importResultsText(text)` accepts a result file, a list of attempts, or the Download results file. It skips invalid JSON, skips attempts whose `assessmentId` is different, and skips attempts whose `id` is already stored (no duplicates). It then re-renders My Results and reports how many were added.
- **Viewing on the parent's computer:** open the same HTML file, go to My Results, and import the result file(s). Each child's attempt then appears in the table, with the same View detail card.
- **Clear all results** asks for confirmation before removing the results key.

### 8.2 Privacy of committed results
- Result files contain the child's name, answers and times. Committing them to git stores them in the repository history, even if the files are later deleted.
- Before the first commit of result files, check the repository's visibility on GitHub. If it is public, make it private or use a private repository for results.
- Do not commit result files to a public repository unless the parent has agreed to it.


## 9. Code rules (learned from bugs)

### 9.1 Define before use
- **Never** reference a `const` or `let` before its line runs. The chapter data (`CHAPTERS`) is evaluated when the script starts, so any helper it calls must be a **function declaration** (`function name() {}`), which is hoisted. A `const` helper used inside `CHAPTERS` causes a "Cannot access before initialization" error that stops the whole script, so **no button works and no question shows**. This happened in the reference file and was fixed by changing `SHADOW_SVG` into `shadowSvg()`.
- Put helper functions above `CHAPTERS` or make sure they are function declarations.

### 9.2 Event handling
- Use one delegated `click` listener on `document` for all buttons: `data-view` (tabs), `data-submit`, `data-reset`, `data-view-attempt`, and the top bar button found by `id === "save-all"`. There is no per-chapter save button any more.
- Use `input` and `change` listeners on `document` for auto-save, and find the chapter from the closest `.view` element.
- Call `saveAttemptFile` synchronously inside the submit click, before any `await`, so the browser still treats it as a user action (required for the save dialog).
- Add listeners for `#name`, `#download`, `#clear` and `#import-file` directly, after the elements exist (scripts run at the end of `<body>`).
- Keep the top bar's `#save-all` and `#topbar-status` ids unchanged; the handler and the tests depend on them.

### 9.3 Escaping
- Escape all user-entered and question text with `escapeHtml` before inserting it into HTML. Only `pic` may contain raw HTML, because it is written by us.

### 9.4 Dates
- For `datetime-local`, build the default with `localNowValue()`, not `toISOString()` (which is UTC and would show the wrong time).

## 10. Build checklist (run before handing over a file)

1. **Syntax:** extract the `<script>` block and run `node --check` on it.
2. **Data:** load the `CHAPTERS` object and check:
   - every `mcq` `answer` is in `options`
   - every `multi` `answers` value is in `options`
   - every `match` right-hand value in `pairs` is in `rights`
   - every `fill` has `accept`, every `short` has `keywords`, every `long` has `model`
   - every question has `explain` (or is `long` with `model`)
   - each chapter has at least 35 questions, and Part B exists
3. **Browser simulation:** run the page in jsdom (`npm i jsdom`) with `url: "http://localhost/"` (localStorage needs a URL). Test at least:
   - questions render for each chapter (count `.q`), and each chapter has a datetime input with a value
   - tab buttons switch views
   - submit with empty date and time is blocked; submit with a date and time shows a result and stores it
   - a wrong and a right answer are scored correctly
   - auto-save writes the draft; a new window with the draft in storage restores the answers
   - the top bar Save progress button saves both chapters and shows its message; the top bar stays present on every view; submit and Clear remove the draft
   - My Results shows attempts; View opens the detail card
   - submit creates a result file named per 8.1 (check the download name or the save-dialog suggested name, and read the file's contents)
   - importing that file on an empty browser state shows the attempt; importing it again adds nothing (duplicate); invalid JSON and another `assessmentId` are rejected with a message
   - changing the name updates the header and title; blank name shows "Student"
   - no errors are raised (`window` `error` events and `alert` calls other than the expected empty-date alert)
   - jsdom does not implement `window.scrollTo` or `scrollIntoView`; stub both in the test (`w.scrollTo = () => {}`, `w.HTMLElement.prototype.scrollIntoView = () => {}`). Their absence is a test-harness limit, not a page error.
4. **File name:** follows section 2.
5. **No external references:** the file must not contain `http://` or `https://` (except the sample URL in the test harness, not the file).
6. **Report:** list which checks were run. Say that the page was **not** tested in a real browser unless it was, and ask the user to click through it once on their device.

## 11. Content rules

- Follow the chapter's curriculum topics only. Keep language simple for a grade 3 child.
- Use only facts that are correct for the grade 3 syllabus and the chapter. Do not add content beyond the chapter.
- Keep explanations to one or two short sentences.
- Keep the question tone friendly and encouraging. Avoid trick questions.
- Results, drafts and dates stay in the browser until a result file is saved (section 8.1). Nothing is sent to any server. Result files are saved to the project's `results/` folder and committed to git by the user.
- Personal details (name, school, etc.) appear only where needed for the assessment (the name field and the header).
- Result files hold personal data. Follow section 8.2 before committing them.

## 12. Change log

- **Spec update 2 (2026-dec-02):** added the new-file checklist (2.1), subject-specific storage keys, and the privacy rules for committed results (8.2).
- **Result files (2026-dec-02):** each submit saves a result file for git; My Results can import result files from another computer (section 8.1).
- **Spec update (2026-dec-02):** synced the spec with the file: removed per-chapter Save progress from the event rules, made `explain` required for all types, added the top bar id rules and jsdom stubs to the test checklist.
- **2026-dec-02 (weekly-3, science):** Save progress moved to a sticky top bar beside My Results; added Part B question types (spelling, relationships, matching, choose-all, short and long answers, pictures, passages); added required date and time at submit; added auto-save and Save progress with resume; header and title follow the student name; fixed a load-order bug where a `const` used by the data stopped the script.
