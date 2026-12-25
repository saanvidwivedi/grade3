// Prints JSON: the exact text that each read-aloud clip must say, taken from the assessment file.
// Usage: node extract_clips.js <assessment.html>
const fs = require("fs");
const html = fs.readFileSync(process.argv[2], "utf8");
const scripts = html.split("<script>").slice(1).map((x) => x.split("</script>")[0]);
const main = scripts.find((x) => x.includes("const CHAPTERS")) || "";
const CH = new Function(main.slice(0, main.indexOf("const STORE_KEY")) + "; return CHAPTERS;")();
const clean = (t) => t.replace(/(^|\s)['‘’"“”]/g, "$1").replace(/['‘’"“”](?=\s|$|[.,!?;:])/g, "")
  .replace(/___+/g, "blank").replace(/\s+/g, " ").trim();
const out = {};
for (const [key, ch] of Object.entries(CH)) {
  (ch.stories || []).forEach((st, si) => {
    out[`story:${key}-${si}`] = st.speak || (st.title.replace(/\s*\(.*\)/, "") + ". " + st.paragraphs.join(" "));
  });
  ch.questions.forEach((q, i) => {
    out[`q:${key}-${i}`] = [(q.label ? q.label + " " : "") + q.q, ...(q.options || [])].join(". ");
  });
}
for (const k of Object.keys(out)) out[k] = clean(out[k]);
out["sample"] = "Hello Saanvi. This is how the read-aloud voice sounds.";
console.log(JSON.stringify(out));
