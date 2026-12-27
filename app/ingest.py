"""PDF -> cleaned, section-aware, de-duplicated chunks with metadata."""
import re, glob, os
import pymupdf

CATEGORY = {"sample_1": "Fixed Deposits & Wealth", "sample_2": "Payments & UPI",
            "sample_3": "Credit Cards", "sample_4": "Savings Accounts",
            "sample_5": "Personal Loans", "sample_6": "KYC & Security"}
HEADING = re.compile(r"^Section ([A-Z\-]*\d+):\s*(.*)")
FAQ = re.compile(r"^(Q\d{3}):")

def clean(line):
    line = re.sub(r"■(?=\s?\d)", "₹", line).replace("**", "")
    return re.sub(r"[ \t]+", " ", line).strip()

def blocks(path):
    """Yield (section, faq_id, page, lines). A new block starts at a section or FAQ."""
    cur = ["Front matter", None, 1, []]
    for page_no, page in enumerate(pymupdf.open(path), 1):
        for raw in page.get_text("text", sort=True).splitlines():
            line = clean(raw)
            if not line or "](#section" in line:      # skip blanks and table of contents
                continue
            h, q = HEADING.match(line), FAQ.match(line)
            if h or q:
                yield tuple(cur)
                section = f"Section {h[1]}: {h[2]}" if h else cur[0]
                cur = [section, q[1] if q else None, page_no, []]
            cur[3].append(line)
    yield tuple(cur)

def dedup_key(text):
    """Ignore generated IDs only, never amounts or rates."""
    t = re.sub(r"\((?:[\w ]+)(?:case|query|inquiry) \d+\)|Q\d{3}:|Section \d+|\b\d+\.\d(?=:)", "", text)
    t = re.sub(r"\b(FB|PAY|SAV|WLTH|SEC)(-[A-Z]+)*-\d+", "", t)
    return re.sub(r"\W+", "", t.lower())

def split(lines, size=1100, overlap=2):
    part = []
    for line in lines:
        if part and len("\n".join(part + [line])) > size:
            yield "\n".join(part)
            part = part[-overlap:]
        part.append(line)
    if part:
        yield "\n".join(part)

def build_chunks(data_dir="data"):
    chunks, seen = [], {}
    for path in sorted(glob.glob(os.path.join(data_dir, "*.pdf"))):
        name = os.path.basename(path)
        for section, faq, page, lines in blocks(path):
            if section == "Front matter":
                continue
            if faq:   # keep question + answer, drop boilerplate bullets and stale reference
                text = "\n".join(lines).split("\n•")[0]
                text = re.split(r"\[Reference", text)[0]
                parts = [text]
            else:
                parts = split(lines)
            for text in parts:
                key = (name, dedup_key(text))
                if key in seen:
                    continue
                seen[key] = True
                title = section.split(": ", 1)[-1]
                body = text if faq or text.startswith("Section") else f"{section}\n{text}"
                chunks.append({"id": len(chunks), "source": name, "page": page,
                    "section": f"{section} ({faq})" if faq else section,
                    "category": CATEGORY.get(name[:-4], "Other"),
                    "text": f"[{CATEGORY.get(name[:-4], '')} | {title}]\n{body}"})
    return chunks
