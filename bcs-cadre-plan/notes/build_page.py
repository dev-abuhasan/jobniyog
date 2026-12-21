# নোটের ফাইলগুলো থেকে ফোনে পড়ার পাতা বানায়: python3 notes/build_page.py
# ফল: notes/page/index.html (এটাই প্রকাশ হয়)। নোট বদলালে আবার চালিয়ে আবার প্রকাশ করতে হবে।
import json, pathlib, datetime

ROOT = pathlib.Path(__file__).resolve().parent.parent
SUBJECTS = [  # (hash id, ট্যাবের নাম, ফাইল)
    ("bangla", "বাংলা ব্যাকরণ", "notes/bangla-grammar.md"),
    ("english", "English Grammar", "notes/english-grammar.md"),
    ("math", "গণিত", "notes/math.md"),
    ("bd", "বাংলাদেশ", "notes/bangladesh-affairs.md"),
    ("current", "সাম্প্রতিক", "current-affairs/2026.md"),
    ("ethics", "নৈতিকতা", "notes/ethics.md"),
    ("literature", "Literature", "notes/english-literature.md"),
    ("viva", "লিখিত ও ভাইভা", "notes/written-viva.md"),
]
data = [{"id": i, "name": n, "md": (ROOT / f).read_text()} for i, n, f in SUBJECTS if (ROOT / f).exists()]
stamp = datetime.datetime.now().strftime("%d/%m/%Y %I:%M %p")
tpl = (ROOT / "notes/page_template.html").read_text()
out = tpl.replace("/*DATA*/", json.dumps(data, ensure_ascii=False).replace("</", "<\\/")).replace("{{STAMP}}", stamp)
(ROOT / "notes/page").mkdir(exist_ok=True)
(ROOT / "notes/page/index.html").write_text(out)
print("ok", len(data), "subjects,", len(out), "bytes")
