# Grade 3 assessments

Assessments for Saanvi, by subject. Each file is a single HTML page that opens in a browser.

**Browse by subject:** https://saanvidwivedi.github.io/grade3/ (choose subjects from the dropdown; the newest assessments are listed first).

**Published folder:** https://saanvidwivedi.github.io/grade3/ (each file below is at that address plus its path, for example `https://saanvidwivedi.github.io/grade3/english/english--chp10-chp12--rev1.html`)

The full specification for building assessments (naming, question counts, hints, read-aloud, topics and the checks) is in [ASSESSMENT-GUIDE.md](ASSESSMENT-GUIDE.md).

## Assessments

| Subject | Chapters                                          | Local file                                                                                                 |
| ------- | ------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| English | Ch 10 The Redbud Tree, Ch 12 Catch a Falling Star | [english/english--chp10-chp12--rev1.html](english/english--chp10-chp12--rev1.html)                         |
| Maths   | Ch 7 and Ch 11                                    | [maths/2026-dec-09---maths--chp07-chp11--rev1.html](maths/2026-dec-09---maths--chp07-chp11--rev1.html)     |
| Maths   | Ch 7 and Ch 11                                    | [maths/2026-dec-09---maths--chp07-chp11--rev2.html](maths/2026-dec-09---maths--chp07-chp11--rev2.html)     |
| Maths   | Ch 7 and Ch 11                                    | [maths/2026-dec-09---maths--chp07-chp11--rev3.html](maths/2026-dec-09---maths--chp07-chp11--rev3.html)     |
| Science | Weekly 3                                          | [science/2026-dec-02---science--weekly-3.html](science/2026-dec-02---science--weekly-3.html)               |
| Science | Weekly 3                                          | [science/2026-dec-02---science--weekly-3-rev2.html](science/2026-dec-02---science--weekly-3-rev2.html)     |
| Social  | Ch 9 and Ch 11                                    | [social/2026-dec-05---social--chp09-chp11--rev1.html](social/2026-dec-05---social--chp09-chp11--rev1.html) |

## Adding or changing an assessment

Every time an assessment is generated or revised, add its row to the table above, and add the same entry to the `ASSESSMENTS` list in `index.html` (the site's subject page). Each revision gets its own row. The rules are in [ASSESSMENT-GUIDE.md](ASSESSMENT-GUIDE.md) (sections 2.1 and 10).

## Publishing an assessment

The site is served from the repository's root, so every committed assessment is published automatically. To publish one:

1. Save it in its subject folder, using the file name pattern in [ASSESSMENT-GUIDE.md](ASSESSMENT-GUIDE.md).
2. Commit and push to `main`.
3. Wait about a minute, then open it at the published address, plus its path from the table.

Nothing in the repository is kept private from the site. Results and private folders are git-ignored, so they are not published.
