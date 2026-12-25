# grade3
Grade 3 Assessments

# Assessment document generation guide

Use this guide when generating a new assessment file for Saanvi (grade 3). Follow it exactly so that files stay consistent across subjects and weeks. The reference implementation is `grade3/science/2026-dec-02---science--weekly-3.html`. When this guide and that file disagree, this guide wins and the file should be updated.

## 1. Output format

- One **single HTML file** and nothing else on disk: no separate `.css`, `.js`, image, font or data files, and no sibling folders needed to open it. The child only double-clicks the file.
- Inline CSS and inline JavaScript go in the file itself. External resources are allowed **by `https://` link only**: JavaScript libraries (e.g. from a CDN), images, CSS, and web fonts. Load them with `<script src="https://…">`, `<link rel="stylesheet" href="https://…">`, `<link rel="preconnect">` and `<img src="https://…">` or `@font-face { src: url("https://…") }`. Use stable, well-known hosts and pin versions (e.g. `@5.3.3`), so the page keeps working.
- The page must still work with no internet for the assessment itself: questions, scoring, drafts and result files depend only on inline code. If an external library is used, it must be optional (e.g. for a picture or a font) and the page must fall back cleanly if the link fails. Results are never sent to any external host.
- Do not use `file://`-relative links (`href="style.css"`, `src="images/a.png"`, `import ... from "./x.js"`). They break when the file is opened alone.
- No Jupyter notebooks. The user has asked for HTML only.
- Layout works at phone width: 16px side gutter (12px under 480px), no horizontal page scroll. Wide tables go in a horizontally scrollable wrapper.
- Light and dark mode: colours are CSS variables on `:root`, redefined under `@media (prefers-color-scheme: dark)` and `:root[data-theme="dark"]`.
- **Self-contained content:** every question must work from what is in the file. If a question refers to a story, the story is included in the file (a `stories` entry shown above the questions, with a `🔊 Read story aloud` button). Write your own short story when needed; do not refer to a book the child may not have open. Pictures are inline SVG or emoji, and every chapter has at least one scene picture.
- **Read aloud (only where audio is needed):** audio is needed only for a **listening exercise** or a **long story or poem** that is followed by questions on it. Those get a `🔊 Read story aloud` button on the story card, and the card appears **directly before** the questions it belongs to (story `at` = that question's index; stories without `at` stay at the top of the chapter). Ordinary questions get **no** read button, and their sections must not say 'press Read question'. A passage the child reads aloud themselves does not need audio.
  - The voice is the **browser's built-in voice** (Web Speech API). Nothing is downloaded and no audio files are stored. The Read-aloud card has a **Voice** list (English voices on the device; British voices are listed first), a **Speed** slider (0.7–1.2, saved on that computer) and a **Test voice** button.
  - Text is read one sentence at a time, with a short pause between sentences. Quote marks are removed, and a blank line is read as 'blank'.
  - Voice quality depends on the device. Chrome and Edge usually have the clearest English voices, because Chrome includes Google's voices. Brave uses the voices provided by the operating system, and on Linux that is often none. If the browser has no English voice, the page says so next to the button. To check, run `speechSynthesis.getVoices().map(v => v.name)` in the browser console.
  - Spoken text must match the page text. The poem is read with its complete lines (the blanks are filled with the correct words).
  - **Stop** (`data-stop-speech`) stops any speech at once. Stopping is not an error and must not show a message. While audio is playing, only the Stop button in the same card as the playing audio shows its active red colour (`stop-active` class). The Stop button is a round control with a square icon, and returns to grey when playback ends.
- Use only plain ASCII-safe text for identifiers. Emoji are allowed in content (e.g. ⚖️, 🔔) but not in code identifiers.

## 2. File naming and location

Use the **chapter pattern** when the assessment covers chapters. Otherwise use the **weekly pattern**.

### 2.0 Patterns

**Chapter pattern:**

```
<subject>--chp<xx>-chp<yy>--rev1.html
```

- No date prefix. (Files made under the older `<yyyy>-<mon>-<dd>---` pattern keep their names; never rename them.)
- `<subject>`: lower-case subject, e.g. `science`.
- `<xx>` and `<yy>`: first and last chapter numbers, two digits, e.g. `10` and `12`.
- `--rev1`: the first revision. Use `--rev2`, `--rev3` and so on for later revisions.
- Example: `science--chp10-chp12--rev1.html`
- Legacy files may use a single dash, such as `-rev2` (e.g. `2026-dec-02---science--weekly-3-rev2.html`). Do not rename them without asking the user. New files always use `--rev<n>`.

**Weekly pattern:**

```
<yyyy>-<mon>-<dd>---<subject>--weekly-<n>--rev<r>.html
```

- `<n>`: week number within the term.
- `--rev<r>`: the revision tag, required (see below).
- Example: `2026-dec-02---science--weekly-3--rev1.html`
- The same rule as the chapter pattern applies: the first file of a week is `--rev1`, then `--rev2`, `--rev3`, and so on, with the same date and week in the name.

**Both patterns:**
- **Every assessment has a revision tag** (`--rev<r>`). The first file is always `--rev1`; a later version of the same assessment is `--rev2`, `--rev3`, and so on. Do not create a file without a tag.
- Save to `<grade>/<subject>/`, e.g. `grade3/social/`.
- Do **not** use descriptive names such as `Saanvi_Grade3_Science_Assessment.html`. The user renames files to this pattern and expects it to be followed.
- Never rename or delete a file the user has already renamed or edited. If a new file is needed, create a new one.

### 2.1 New-file checklist (values to change every time)
When copying the reference file for a new subject or week, change these and nothing else in the logic:

| Where                                    | What to set                                                                                                                                                                                                                                                                 |
| ---------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `<title>` and `<h1>`                     | Subject and assessment name (the student name part is handled by 3.3)                                                                                                                                                                                                       |
| `ASSESSMENT_ID`                          | The new file name without `.html`, e.g. `2026-dec-09---maths--weekly-4`                                                                                                                                                                                                     |
| `STORE_KEY`                              | `<student>-<subject>-results-v1`, e.g. `saanvi-maths-results-v1`                                                                                                                                                                                                            |
| `DRAFT_PREFIX`                           | `<student>-<subject>-draft-v1-<ASSESSMENT_ID>-`, e.g. `saanvi-maths-draft-v1-2026-dec-09---maths--weekly-4-`. Including the assessment id stops a draft saved for one file from being restored into another file (files opened from the same folder share browser storage). |
| `CHAPTERS`                               | Chapter keys (`ch7`, `ch8`, …), titles and questions. Chapter keys must match the tab `data-view` values and the `<section id="view-…">` ids                                                                                                                                |
| `TOPICS`                                 | One list per chapter key, from the workbook's "I can" statements (section 3.5a). Update the `qs` indexes whenever questions change                                                                                                                                          |
| Download file name                       | `<student>-<subject>-results-<yyyy-mm-dd>.json`                                                                                                                                                                                                                             |
| Header / tab title                       | Use the subject name                                                                                                                                                                                                                                                        |
| Header subtitle (`<p>` under the `<h1>`) | Chapter titles, e.g. `Chapter 9: … • Chapter 11: …`                                                                                                                                                                                                                         |

- **Update `README.md` and `index.html` (required):** every time an assessment file is generated or revised, add its row to the assessment table in `README.md` (subject, chapters and local file), and add the same entry to the `ASSESSMENTS` list in the root `index.html` (the subject page on the site). A new revision gets its own entry.
- Keys must include the subject. The science file uses `saanvi-science-…`; reusing those keys in another subject would mix their results and drafts.
- Do not change the logic sections (3.3, 6, 8.1, 9) when adapting the file. If a bug is fixed in one file, fix the spec and the reference file too.

## 3. Page structure

### 3.1 Header
- `<h1>Grade 3 <Subject> Assessment – <span id="header-name">Saanvi</span></h1>`, using the subject name (e.g. Social Studies).
- The `<span id="header-name">` must update when the student name changes (see 3.3). The `<title>` must also update.

### 3.1a Layout (required)
- The page is one centred column, at most 760 px wide. The header title, the chapter line and the content all share that column and are centred.
- Every action button (Read story aloud, Stop, Show hint) has the same height (42 px), text size and rounded shape, so they line up. The Stop button is round with a square icon (3.5 and section 1).

### 3.2 Student name
- A text input with `id="name"` and default value `Saanvi`.
- Blank name displays as `Student` in the header and in saved results.

### 3.3 Name sync (required)
```js
function updateNameDisplay() {
  const name = $("name").value.trim() || "Student";
  $("header-name").textContent = name;
  document.title = `${name} – Grade 3 <Subject> Assessment`;   // subject name, as in the h1
}
$("name").addEventListener("input", updateNameDisplay);
updateNameDisplay();
```
Do not hard-code the name anywhere except the default value of the input and the initial header span.

### 3.4 Tabs
- A sticky top bar (`<nav class="topbar">`, `position: sticky; top: 0`) stays visible while scrolling. It contains, in this order: one tab button per chapter (`data-view="ch7"`, `data-view="ch8"`, …), **Topics** (`data-view="topics"`), **My Results** (`data-view="history"`), **Save progress** (`id="save-all"`), and a status line (`id="topbar-status"`).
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

### 3.5b Stories and links (required)
- A chapter's story cards appear at the top of the chapter, unless the story has `at` set to a question index. Then its card appears **directly before** that question and its section heading. Use this for a listening exercise or a poem (see section 1 for when a story needs a read-aloud button).
- A section heading that names a story in quotes (for example `'Buzzy and Petal'`) links to that story card. The link is an `<a class="story-link" href="#story-<key>-<n>">` and the card has `id="story-<key>-<n>"`. Clicking it scrolls to the card.
- Both rules are built into the reference file and must be kept when adapting it (see 2.1).

### 3.5a Topics view (required)
- A **Topics** tab (`data-view="topics"`, `<section id="view-topics">`) sits between the chapter tabs and My Results. It is generated from a `TOPICS` object with one list per chapter key.
- **Source of topics:** the topics come from the shared material. Use the workbook's **"I can"** statements (the box at the foot of each worksheet), one topic per statement, in the workbook's order. Where a worksheet has no "I can" box, write a short topic in the same style and say so in the report.
- **Each topic** is `{ name, qs: [...] }`, where `qs` lists the 0-based indexes of the questions that cover it. A topic can cover several questions, and one question may be listed under more than one topic.
- **Ticks are computed, not typed:** a topic shows **✔** (class `covered`) when `qs` is not empty and every index exists in that chapter's `questions`. Otherwise it shows **☐** (class `not-covered`). A topic with no questions (for example "Recite the poem by heart") must show ☐. Do not tick a topic by hand.
- **Each chapter card** shows "N of M topics covered in this assessment", a table with the tick, the topic name, and the question numbers (for example "Q13–Q19, Q25–Q30"; `questionRanges()` groups consecutive numbers).
- **Build rule:** when questions are added, removed or re-ordered (for example when trimming to the revision count in section 4), update every `qs` list in the same change. Removing questions shifts their numbers, so check the Topics tab again.

### 3.6 My Results view
- Summary table per chapter: attempts, best %, latest score.
- Table of all attempts (newest first): date & time entered, student, chapter, score, View button.
- Attempt detail card (`id="detail-card"`) opened by View.
- Buttons: **Download results (.json)** (all attempts in this browser) and **Clear all results** (with a confirmation prompt).
- **Import results file** (`<input type="file" id="import-file" accept=".json">`) with a status line (`id="import-status"`). Used on the parent's computer to view results saved on the child's computer (see 8.1).

## 4. Question counts and parts

- **Question count depends on the revision tag. Use exactly these numbers per chapter (or per assessment for weekly files):**
  - **`--rev1`** (first revision): **50 questions**.
  - **`--rev2`**: **35 questions**.
  - **`--rev3` and later**: **15 questions**.
- Arrange questions as:
  - **Part A (core, ~15–20 questions):** fill-in, single choice (MCQ), and concept questions on the chapter's main ideas.
  - **Part B (the rest):** spelling, relationships between units and facts, matching, choose-all-that-apply, short and long answers, pictures, and paragraph reading. A first revision with 50 questions has about 20 in Part A and 30 in Part B.
- Mark the start of Part B with a comment in the data: `/* ---- Part B: ... ---- */`.
- The reference file (`weekly-3`) has 55 questions per chapter.

## 5. Question types

Each question is an object in the chapter's `questions` array:

| Field     | Required                                      | Meaning                                                                                                                                                        |
| --------- | --------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `type`    | yes                                           | One of the six types below                                                                                                                                     |
| `q`       | yes                                           | Question text                                                                                                                                                  |
| `explain` | yes, for every type including `long`          | Shown after submit for every question                                                                                                                          |
| `passage` | optional                                      | Passage text; shown once above the first question that has it                                                                                                  |
| `pic`     | optional                                      | HTML for a picture shown above the question (inline SVG or emoji `<div>`)                                                                                      |
| `section` | optional (first-revision files should use it) | Heading shown above the first question of a PDF section, e.g. `"2. Choose the correct answer."`. Shown once, like `passage`.                                   |
| `label`   | optional                                      | Question label as printed in the PDF, e.g. `"a."`, `"b."`, `"1."`. Shown before the question text. Case-study sub-questions always use letters (`a.`, `b.` …). |

| `type`  | Required fields                                                                   | Input control            | Scoring                                                                              |
| ------- | --------------------------------------------------------------------------------- | ------------------------ | ------------------------------------------------------------------------------------ |
| `mcq`   | `options`, `answer` (one of `options`)                                            | radio buttons            | Auto. Single correct option.                                                         |
| `multi` | `options`, `answers` (all correct options)                                        | checkboxes               | Auto. The ticked set must equal `answers`.                                           |
| `fill`  | `accept` (accepted answers)                                                       | text box                 | Auto. Case-insensitive, trimmed. Used for fill-in, spelling, and unit relationships. |
| `match` | `pairs` (`[left, right]` list), `rights` (right-hand values in a different order) | one select per left item | Auto. Every pair must be correct.                                                    |
| `short` | `keywords`                                                                        | text area (2 rows)       | Auto. Correct if the answer contains any keyword (case-insensitive).                 |
| `long`  | `model` (model answer text)                                                       | text area (5 rows)       | **Not scored.** Marked ✎. Model answer shown after submit.                           |

### 5.0 Mimic the shared textbook or workbook (required for `--rev1`)
- **When the user shares textbook (tb) or workbook (wb) PDFs** as reference, the **first revision** (`--rev1`) copies the PDF's layout as closely as the six question types allow. Use the PDF's own section headings, numbering, question wording patterns, answer formats and contexts (names, places, everyday objects). Numbers may change so that answers are not copied.
- **Sections, in the PDF's order and with its headings.** Each PDF exercise or worksheet becomes a `section` (e.g. `"Exercise 7.1"`, `"Choose the correct answer."`, `"Fill in the blanks."`, `"Match the columns."`, `"Classify."`, `"Story sums."`, `"Case-study based questions."`, `"HOTS"`, `"Challenge"`, `"Mental Maths"`, `"Spot the error"`, `"Wonder Wander"`, `"Let's Practise"`, `"Do It Now"`). Keep the PDF's own heading words. Put the `section` on the first question of each section.
- **Numbering as printed.** Numbered items use `label` (`"1."`, `"2."`). Sub-items use letters (`"a."`, `"b."`, `"c."`), as the PDF does, and the letter stays in the label, not in `q`.
- **Multiple-choice options as printed.** When the PDF gives options as `i. ii. iii. iv.`, the page shows the same labels (`i.`, `ii.`, `iii.`, `iv.`) in front of each option (the options are stored in order; the labels are added by the page). When the PDF uses `a. b. c. d.`, use those labels instead. Keep the PDF's option count (usually 4).
- **Long text, as in the PDF.** Use the PDF's longer item types, not only one-line prompts:
  - **Story sums:** 2 to 4 sentences of context, then the question. Multi-step sums (e.g. find the age first, then the other age) are typical.
  - **HOTS and challenge items:** a short scenario (2 to 4 sentences) that needs reasoning before the answer. Use `fill` or `mcq`.
  - **Case-study groups:** one `passage` of 3 to 6 sentences (or a table as text), shared by 3 to 4 sub-questions labelled `a.`–`d.`. The PDF's "Read the paragraph and answer" groups follow this pattern.
  - **Calendars and timetables:** give the dates or times as text in the passage (e.g. "Saturday 3rd October"), then ask about them.
- **Match the PDF's task types.** Map each PDF style to the six question types in section 5. For example, classify and timeline-ordering tasks use `match`. Concept maps use `fill`. Spot-the-error tasks use `fill` (the corrected value) or `short`. "Fill the boxes" with a worked table use `fill`.
- **Minimum content of each first revision (50 questions per chapter):** at least one story-sum scenario of 3 or more sentences, at least one case-study group (3 or more sub-questions sharing one passage), at least one HOTS or challenge item, at least one spot-the-error item, and at least one long answer. The rest follow the PDF's section mix.
- **Later revisions** (`--rev2`, `--rev3`, …) ask the same facts in **tricky and innovative ways**: scenarios, short passages, "which is NOT", reversed questions, reasoning ("why"), multi-step questions, and tricky distractors. Do not copy PDF questions word for word.
- The PDFs are the source of facts only. Do not use the handwritten answers on the scans as answer keys.

### 5.1 Writing rules by type
- **Spelling** (`fill`): ask with a clear definition, e.g. "Spell the word for the amount a container can hold." Accept only the correct spelling, plus accepted variants (`litre`/`liter`).
- **Units and relationships** (`fill`): e.g. `1 hour = ___ minutes`. Accept numeral and word (`60`, `sixty`).
- **Single choice** (`mcq`): exactly one correct option; distractors must be clearly wrong for a grade 3 child. Show the PDF's option labels (`i.`–`iv.` or `a.`–`d.`, see 5.0).
- **Choose all** (`multi`): at least 3 options and 2 or more correct answers. Say "Choose all that apply" or "Tick all the correct answers" in the question text.
- **Matching** (`match`): 3 to 4 pairs. `rights` must contain every right-hand value, shuffled so it is not in pair order.
- **Short answer** (`short`): list 4 or more keywords that cover reasonable answers, e.g. `["everyone", "same", "fixed", "anywhere"]`. Make sure a keyword cannot be matched by accident in a wrong answer (avoid very short keywords such as `a` or `is`).
- **Long answer** (`long`): ask for an explanation or description. Give a `model` answer of 2 to 3 sentences.
- **Pictures** (`pic`):
  - Use an inline SVG from a helper function, or an emoji: `'<div class="emoji">⚖️</div>'`.
  - Prefer inline SVG (no `xmlns` attribute is needed) or emoji. An external image is allowed only by an `https://` link in `<img src>` (section 1), and it must have a text `alt` and must not be needed for the question to make sense.
  - Helpers already in the file: `rulerSvg(cm)` (ruler with a pencil of the given length) and `shadowSvg()` (light, box, and shadow).
  - Write new picture helpers as **function declarations** (see 9.1).
- **Passages** (`passage`): set the same passage string on every question that uses it, and put them next to each other in the array. The page shows the passage once.
- **Hints** (`hint`, optional, shown with a `💡 Show hint` button): never reveal the answer or show it in the question text. For a synonym question, give an **opposite** of the answer (e.g. "The opposite of 'easy'"). For an antonym question, give a **synonym** of the answer (e.g. "Same meaning as 'sad'"). Otherwise give a short nudge about where to look.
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
- Draft storage key: `DRAFT_PREFIX` + `<chapterKey>`, where `DRAFT_PREFIX` follows section 2.1 (e.g. `saanvi-social-draft-v1-2026-dec-05---social--chp09-chp11--rev1-ch9`). Stored value: `{ "savedAt": ISO string, "answers": [ ...one entry per question... ] }`. Each entry is a string (mcq, fill, short, long), an array of strings (multi), or an array of strings in pair order (match).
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

- Results key: `STORE_KEY` from section 2.1, e.g. `saanvi-social-results-v1` (a versioned array in `localStorage`). Bump the version only if the stored structure changes, and then add a migration.
- Each attempt also stores `assessmentId` (the file name without `.html`, held in the constant `ASSESSMENT_ID`).
- Each attempt stores: `id` (Date.now), `student`, `chapter`, `chapterTitle`, `enteredAt`, `submittedAt` (ISO), `score`, `total`, `pct`, and `items`. Each item stores: `no`, `question`, `given`, `correct` (true/false), `ungraded` (true/false), `correctAnswer`, `explain`.
- Show a warning if saving the result fails: "Could not save this result in the browser. Use 'Download results' before closing."
- Old attempts without `enteredAt` must still display (fall back to `submittedAt`/`date`).
- **Download results (.json)** saves the full array as `<student>-<subject>-results-<yyyy-mm-dd>.json`.

### 8.1 Result files (required: results must leave the browser)
The browser's `localStorage` lives on one computer only, so each submit also creates a **result file** that can be committed to git and imported elsewhere.
- **On submit:** `saveAttemptFile(attempt)` runs directly inside the submit click. If `window.showSaveFilePicker` exists (Chromium-based browsers), it opens a save dialog so the file can go straight into the project's `results/` folder. Otherwise it downloads the file. If the save dialog is cancelled, the status line says so.
- **File name:** `<ASSESSMENT_ID>--<student>--<chapter>--<enteredAt with : and T replaced by ->.json`, e.g. `2026-dec-02---science--weekly-3--Saanvi--ch7--2026-12-02-09-30.json`.
- **File content:** `{ "format": "assessment-result", "version": 1, "assessmentId": "...", "attempts": [ attempt ] }`.
- **Suggested repo location:** `grade3/<subject>/results/`. Commit and push these files with git; the assessment HTML file is not changed by results.
- **Import:** `importResultsText(text)` accepts a result file, a list of attempts, or the Download results file. It skips invalid JSON, skips attempts whose `assessmentId` is different, and skips attempts whose `id` is already stored (no duplicates). It then re-renders My Results and reports how many were added.
- **Viewing on the parent's computer:** open the same HTML file, go to My Results, and import the result file(s). Each child's attempt then appears in the table, with the same View detail card.
- **Clear all results** asks for confirmation before removing the results key.

### 8.4 Subject page (`index.html` at the repository root)
- `index.html` is the site's home page. It lists the assessments with a multi-select subject dropdown. Each selected subject gets its own section (alphabetical), listing only that subject's assessments.
- Every assessment is one entry in the `ASSESSMENTS` array: `{ subject, chapters, file, date }`.
  - `subject`: the subject name exactly as it should appear, for example `Maths`. A new subject appears in the dropdown automatically.
  - `chapters`: the same text as the README table.
  - `file`: the path from the repository root, for example `maths/2026-dec-09---maths--chp07-chp11--rev2.html`.
  - `date`: the `yyyy-mm-dd` from the file name, or `""` if the name has no date (such entries are listed last).
- Order inside each subject: newest `date` first; for the same date, the highest revision first. The revision is the number after `rev` in the file name, and a file with no `rev` tag counts as revision 1.
- Links open in a new tab (`target="_blank"`, `rel="noopener"`).
- Keep the page free of results, private material and anything that is not an assessment.

### 8.2 Privacy of committed results
- Result files contain the child's name, answers and times. Committing them to git stores them in the repository history, even if the files are later deleted.
- Before the first commit of result files, check the repository's visibility on GitHub. If it is public, make it private or use a private repository for results.
- Do not commit result files to a public repository unless the parent has agreed to it.


### 8.3 Publishing (GitHub Pages)
- The published site is https://saanvidwivedi.github.io/grade3/. It is served from the repository root, so every committed file is public. The repository is public.
- Only commit assessment files and the guide. Results, private material and tools must stay out of git (the `results` and `private` folders are git-ignored).
- The list of assessments is kept in `README.md` (table) and in the `ASSESSMENTS` list of the root `index.html` (section 8.4). Add an entry to both for every assessment.
- **Custom domain (live):** `https://grade3.ajaydwivedi.com/`, set up with a Cloudflare `CNAME` record to `saanvidwivedi.github.io` and the repo's `CNAME` file. The old `https://saanvidwivedi.github.io/grade3/` address redirects to it. Use the custom domain in new links.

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

**Before handing over:** add or update the row for this file in `README.md` and its entry in the `ASSESSMENTS` list of `index.html` (2.1 and 8.4).

**Triple check (required):** check the file in three separate passes, and report each pass:
1. **Structure and data:** items 1 and 2 below (syntax, data, counts, and the rules in sections 4 and 5).
2. **Content:** for every question, check that the answer key is right according to the story or material in the file, that the question is answerable from the file alone, and that the question text does not reveal the answer (including hints and brackets). Check the topics tab against the questions.
3. **Browser:** item 3 below (run the page in a simulated browser and check the behaviour).

If a pass finds a problem, fix it and run all three passes again.

1. **Syntax:** extract the `<script>` block and run `node --check` on it.
2. **Data:** load the `CHAPTERS` object and check:
   - every `mcq` `answer` is in `options`
   - every `multi` `answers` value is in `options`
   - every `match` right-hand value in `pairs` is in `rights`
   - every `fill` has `accept`, every `short` has `keywords`, every `long` has `model`
   - every question has `explain` (or is `long` with `model`)
   - the question count matches section 4 for the file's revision tag: exactly 50 for `--rev1`, 35 for `--rev2`, 15 for `--rev3` and later
   - Part B exists and its `/* ---- Part B ... ---- */` marker is present
   - for a `--rev1` made from shared PDFs, the question styles match section 5.0 (classify, ordering and concept-map styles where the PDFs use them)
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
   - read aloud (section 1): an ordinary question has no `Read question` button; a listening or poem story has `Read story aloud`; with a fake `speechSynthesis` (a `getVoices` list, a `speak` function and `cancel`), the first sentence is spoken with the chosen voice; only the Stop button in the playing card gets `stop-active`; Stop cancels speech and clears the red colour
   - story placement (3.5b): a story with `at` appears directly before its question and section heading, and stories without `at` appear at the top; a section heading's quoted story name is a `story-link` whose target `id` exists, and clicking it scrolls to that card
   - the page has no leftover code for removed features (no clip player, no external voice worker, no `Read question` button on ordinary questions)
   - jsdom does not implement `window.scrollTo` or `scrollIntoView`; stub both in the test (`w.scrollTo = () => {}`, `w.HTMLElement.prototype.scrollIntoView = () => {}`). Their absence is a test-harness limit, not a page error.
4. **File name:** follows section 2.
5. **External references:** the file may load resources only over `https://` (section 1). Check that there is no `http://` link (plain http is not allowed), no `src`/`href` pointing to a local relative path, and every `https://` URL is in the list of intended resources. Test with the network blocked as well: the questions, scoring, drafts and result files must still work.
6. **Topics:** every topic's `qs` indexes exist in its chapter; every ✔ topic has questions that really cover it; every ☐ topic is listed as not covered in the report.
7. **Report:** list which checks were run, and the result of each of the three passes. Say that the page was **not** tested in a real browser unless it was, and ask the user to click through it once on their device.

## 11. Content rules

- Follow the chapter's curriculum topics only. Keep language simple for a grade 3 child.
- Use only facts that are correct for the grade 3 syllabus and the chapter. Do not add content beyond the chapter.
- Keep explanations to one or two short sentences.
- Keep the question tone friendly and encouraging. Avoid trick questions in `--rev1`. Later revisions may be tricky (section 5.0), but must stay fair for a grade 3 child.
- Results, drafts and dates stay in the browser until a result file is saved (section 8.1). Nothing is sent to any server, even when external libraries or images are loaded. Result files are saved to the project's `results/` folder and committed to git by the user.
- Personal details (name, school, etc.) appear only where needed for the assessment (the name field and the header).
- Result files hold personal data. Follow section 8.2 before committing them.

## 12. Change log

- **Spec update 26 (2026-12-25):** the guide now covers the browser-voice troubleshooting (section 1), legacy file names (2.0), the planned custom domain (8.3), and browser checks for read-aloud, Stop, story placement and links (10). The test scripts are not part of the repo; recreate them with jsdom when needed.
- **Spec update 25 (2026-12-25):** subject page rules (8.4): one section per subject, sort order, entry fields; README and subject page are both updated for every assessment (2.1 and 10).
- **Spec update 24 (2026-12-25):** the root `index.html` is the subject page on the site: multi-select subject dropdown, newest first, links open in a new tab. It must be updated with each assessment (2.1).
- **Spec update 23 (2026-12-25):** story placement and story links (3.5b); `README.md` must be updated for every generated or revised assessment (2.1 and 10); Markdown tables aligned.
- **Spec update 22 (2026-12-25):** added the centred layout and shared button height (3.1a) and the publishing rules (8.3). The assessment list is in `README.md`.
- **Spec update 21 (2026-12-25):** read aloud uses the browser's built-in voices, read one sentence at a time, with voice, speed and test controls (section 1). The Kokoro voice and its worker are no longer used.
- **Spec update 20 (2026-12-25):** a section heading that names a story in quotes (e.g. 'Buzzy and Petal') links to that story card (section 1).
- **Spec update 19 (2026-12-25):** a listening exercise or poem card appears directly before its questions, not at the top of the chapter (section 1).
- **Spec update 18 (2026-12-25):** read-aloud buttons are only for listening exercises and long stories or poems followed by questions (section 1). The per-question `Read question` button is removed.
- **Spec update 17 (2026-12-25):** read aloud no longer uses embedded recordings. It uses the Kokoro voice from the StreamingKokoroJS site, loaded at run time (section 1). The `tools/read-aloud` clip scripts are no longer used by the assessment.
- **Spec update 16 (2026-12-25):** read aloud uses an embedded Indian English female voice (recorded clips, rebuilt by `tools/read-aloud/build_clips.py`), with a speed control and a test button. Browser speech is only a fallback.
- **Spec update 15 (2026-12-25):** read aloud is spoken sentence by sentence, has voice and speed controls and a test button, and Stop works at once (section 1).
- **Spec update 14 (2026-12-25):** the Topics tab is now fully specified (section 3.4 tab list, section 3.5a, section 2.1 `TOPICS` row, section 10 topics check). The triple-check rule (section 10) is unchanged; it covers the Topics tab in pass 2 (content).
- **Spec update 13 (2026-12-25):** added a triple-check rule (section 10). Every assessment has a **Topics** tab. It lists the topics from the shared material (taken from the workbook's "I can" statements), with a tick (✔) for each topic the questions cover and a box (☐) for each topic they do not. The question numbers for each topic are shown.
- **Spec update 11 (2026-12-25):** revision tags and counts. Every assessment name carries a revision tag (`--rev1`, `--rev2`, ...), and the first file is always `--rev1`. Weekly names now use the same tag (`--rev<r>`), which closes the open point about weekly first revisions. Question counts are now exact: `--rev1` 50, `--rev2` 35, `--rev3` and later 15 per chapter. Existing files are not renamed or changed by this update; files that do not match the new counts (for example the English rev1 file, which has 64 and 59 questions) need to be brought in line.
- **Spec update 12 (2026-12-25):** section 1 adds the self-contained content rule (stories are in the file, with pictures and read-aloud buttons). Passages that repeat the story are removed in favour of the story shown above the questions.
- **Spec update 10 (2026-12-25):** the chapter file name pattern in section 2.0 no longer has a date prefix: `<subject>--chp<xx>-chp<yy>--rev1.html`, e.g. `science--chp10-chp12--rev1.html`. Existing files keep their names.
- **Spec update 9 (2026-12-25):** section 1 changed. The assessment is still one HTML file with no extra files on disk, but external `https://` resources (JavaScript libraries, images, CSS, fonts) are now allowed, so the page can use them. Sections 5.1 (pictures) and 10 (checklist, item 5) updated to match. The reference file and existing assessment files are not changed by this update.
- **Spec update 8 (2026-12-05):** section 5.0 now asks first revisions to mimic the shared PDFs as closely as possible: the PDF's section headings and numbering, `i.`–`iv.` option labels, longer story-sum, HOTS and case-study items, and a minimum content mix per chapter. Added the optional `section` and `label` fields to section 5 (display only). Implementation note: the page code needs a small change in `buildChapter` to show `section`, `label` and option labels; the reference file and existing first-revision files do not yet have these, so they must be updated before they follow this spec.
- **Spec update 7 (2026-12-05):** tidied the spec: removed a stray line; split section 2 into the chapter and weekly patterns and flagged the weekly first-revision count as an open point; made the header, title, storage keys, download name and repo location subject-neutral; corrected the reference count; made the build checklist follow the revision counts; reconciled the trick-question rule with section 5.0.
- **Spec update 6 (2026-12-05):** added section 5.0: first revisions follow the question styles of shared textbook and workbook PDFs; later revisions ask the same facts in tricky, innovative ways.
- **Spec update 5 (2026-12-05):** question counts by revision (section 4): first revision at least 50 per chapter, later revisions 15 per chapter.
- **Spec update 4 (2026-12-05):** added the chapter-based file name pattern `<yyyy>-<mon>-<dd>---<subject>--chp<xx>-chp<yy>--rev1.html` (section 2).
- **Spec update 3 (2026-12-02):** added the `-rev2` / `-rev3` suffix rule for revised or retest files (section 2), and made `DRAFT_PREFIX` include the assessment id (section 2.1).
- **Spec update 2 (2026-dec-02):** added the new-file checklist (2.1), subject-specific storage keys, and the privacy rules for committed results (8.2).
- **Result files (2026-dec-02):** each submit saves a result file for git; My Results can import result files from another computer (section 8.1).
- **Spec update (2026-dec-02):** synced the spec with the file: removed per-chapter Save progress from the event rules, made `explain` required for all types, added the top bar id rules and jsdom stubs to the test checklist.
- **2026-dec-02 (weekly-3, science):** Save progress moved to a sticky top bar beside My Results; added Part B question types (spelling, relationships, matching, choose-all, short and long answers, pictures, passages); added required date and time at submit; added auto-save and Save progress with resume; header and title follow the student name; fixed a load-order bug where a `const` used by the data stopped the script.
