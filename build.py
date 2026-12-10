#!/usr/bin/env python3
"""Build the course site: lessons-src/*.md -> lessons/*.html, plus index.html.

Source format: header lines "key: value", then sections that start with
===PODCAST, ===GUIDE, ===QUIZ and ===LAB. See README for the block syntax.
"""
import html, json, re, pathlib
import markdown

ROOT = pathlib.Path(__file__).parent
SRC = ROOT / "lessons-src"
OUT = ROOT / "lessons"

MANIFEST = [
    ("l1", "01-how-llms-work", "1", "How LLMs work", "Foundations"),
    ("l2", "02-prompting-for-legal-work", "2", "Prompting for legal work", "Foundations"),
    ("l3", "03-context-retrieval-rag", "3", "Context, retrieval and RAG", "Foundations"),
    ("l4", "04-train-or-build-a-context-layer", "4", "Train, fine-tune or build a context layer", "Strategy"),
    ("l5", "05-comparing-the-major-models", "5", "Comparing the major models", "Strategy"),
    ("l6", "06-legal-ai-vendor-landscape", "6", "The legal AI vendor landscape", "Strategy"),
    ("l7", "07-projects-and-knowledge-bases", "7", "Projects and knowledge bases", "Building blocks"),
    ("l8", "08-skills", "8", "Skills", "Building blocks"),
    ("l9", "09-agents-and-claude-code", "9", "Agents and Claude Code", "Building blocks"),
    ("l10", "10-connectors-mcp", "10", "Connectors for Microsoft 365 and iManage", "Building blocks"),
    ("l11", "11-the-data-lake", "11", "The data lake: iManage, permissions, ethical walls", "Firm environment"),
    ("l12", "12-ethics-security-governance", "12", "Ethics, security and governance", "Firm environment"),
    ("l13", "13-testing-output-quality", "13", "Testing output quality", "Firm environment"),
    ("l14", "14-rollout-and-consulting-playbook", "14", "Rollout and the consulting playbook", "Firm environment"),
    ("s1", "s1-matter-workspace", "S1", "Harrow & Pike's matter workspace", "Build sprint"),
    ("s2", "s2-firm-qa-layer", "S2", "Firm-wide Q&A layer", "Build sprint"),
    ("s3", "s3-contract-review-workflow", "S3", "Contract review workflow", "Build sprint"),
    ("s4", "s4-due-diligence-at-scale", "S4", "Due diligence at scale", "Build sprint"),
    ("s5", "s5-handbook-review-and-demo", "S5", "L&E handbook review and demo", "Build sprint"),
]
UNITS = ["Foundations", "Strategy", "Building blocks", "Firm environment", "Build sprint"]
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Caveat:wght@600&family=Libre+Franklin:wght@400;600;700;800&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&display=swap" rel="stylesheet">'

e = html.escape


def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:48]


def parse(path):
    text = path.read_text()
    parts = re.split(r"^===(\w+)\s*$", text, flags=re.M)
    head, secs = parts[0], {}
    for i in range(1, len(parts), 2):
        secs[parts[i].upper()] = parts[i + 1].strip("\n")
    meta = {}
    for line in head.splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, secs


class Blocks:
    def __init__(self, prefix):
        self.store, self.n, self.prefix, self.notes = [], 0, prefix, 0

    def put(self, htmlstr):
        self.store.append(htmlstr)
        return f"\n\nXBLK{len(self.store)-1}XBLK\n\n"

    def uid(self, kind):
        self.n += 1
        return f"{self.prefix}{kind}{self.n}"


def render_md(src, B, notes_counter):
    def fenced(m):
        kind, arg, body = m.group(1), m.group(2).strip(), m.group(3)
        if kind in ("prompt", "code"):
            label, withids = arg, []
            if "|" in arg:
                label, opt = [x.strip() for x in arg.split("|", 1)]
                if opt.startswith("with="):
                    withids = [x.strip() for x in opt[5:].split(",") if x.strip()]
            pid = B.uid("p")
            ids = ",".join(withids + [pid])
            btn = "Copy document + prompt" if withids else ("Copy" if kind == "code" else "Copy prompt")
            lbl = f'<p class="lbl">{e(label)}</p>' if label else ""
            cls = "prompt code" if kind == "code" else "prompt"
            pri = " pri" if withids else ""
            return B.put(f'<div class="{cls}">{lbl}<pre id="{pid}">{e(body)}</pre><div class="bar2"><button class="btn{pri}" data-copy="{ids}" type="button">{btn}</button></div></div>')
        if kind == "doc":
            did, summ = [x.strip() for x in arg.split("|", 1)]
            return B.put(f'<details><summary>{e(summ)}</summary><pre class="doc" id="{did}">{e(body)}</pre></details><div class="docbar"><button class="btn" data-copy="{did}" type="button">Copy document</button></div>')
        if kind == "say":
            sid = B.uid("say")
            return B.put(f'<p class="say" id="{sid}">{e(body.strip())}</p><button class="btn" data-copy="{sid}" type="button">Copy talking points</button>')
        return m.group(0)

    src = re.sub(r"```(prompt|code|doc|say)([^\n]*)\n(.*?)\n```", fenced, src, flags=re.S)

    def boxed(m):
        kind, arg, body = m.group(1), m.group(2).strip(), m.group(3)
        inner = md(body, B, notes_counter)
        if kind == "key":
            return B.put(f'<details class="key"><summary>{e(arg)}</summary><div>{inner}</div></details>')
        if kind == "more":
            return B.put(f'<details><summary>{e(arg)}</summary><div>{inner}</div></details>')
        if kind == "idea":
            return B.put(f'<div class="idea">{inner}</div>')
        return m.group(0)

    src = re.sub(r"^:::(key|more|idea)([^\n]*)\n(.*?)\n:::\s*$", boxed, src, flags=re.S | re.M)

    def single(m):
        kind, arg = m.group(1), m.group(2).strip()
        if kind == "notes":
            notes_counter[0] += 1
            nid = f"n{notes_counter[0]}"
            return B.put(f'<label for="{nid}">{e(arg)}</label><textarea id="{nid}" data-label="{e(arg)}"></textarea>')
        if kind == "myth":
            a, b = [x.strip() for x in arg.split("||", 1)]
            return B.put(f'<div class="myth"><p class="m">{inline(a)}</p><p>{inline(b)}</p></div>')
        return m.group(0)

    src = re.sub(r"^:::(notes|myth) (.+)$", single, src, flags=re.M)
    src = re.sub(r"^(###.*?)\s*\{([^}]+)\}\s*$", lambda m: f'{m.group(1)} <span class="t">{e(m.group(2))}</span>', src, flags=re.M)
    return md(src, B, notes_counter)


def inline(s):
    out = markdown.markdown(s)
    return re.sub(r"^<p>(.*)</p>$", r"\1", out, flags=re.S)


def md(src, B, notes_counter):
    out = markdown.markdown(src, extensions=["tables", "sane_lists"])
    out = out.replace("<table>", '<div class="scroll"><table class="stack">').replace("</table>", "</table></div>")
    for _ in range(3):
        out = re.sub(r"<p>XBLK(\d+)XBLK</p>", lambda m: B.store[int(m.group(1))], out)
        out = re.sub(r"XBLK(\d+)XBLK", lambda m: B.store[int(m.group(1))], out)
    out = re.sub(r'<a href="(https?://[^"]+)">', r'<a href="\1" target="_blank" rel="noopener">', out)
    return out


def add_ids(htmlstr, prefix):
    toc = []

    def h3(m):
        text = re.sub(r"<[^>]+>", "", m.group(1))
        text = re.sub(r"\s+\d+ min$", "", text).strip()
        hid = f"{prefix}-{slugify(text)}"
        toc.append((hid, text))
        return f'<h3 id="{hid}">{m.group(1)}</h3>'

    return re.sub(r"<h3>(.*?)</h3>", h3, htmlstr), toc


def parse_quiz(src):
    qs, cur = [], None
    for line in src.splitlines():
        line = line.rstrip()
        if line.startswith("? "):
            cur = {"q": line[2:].strip(), "o": [], "a": -1, "e": ""}
            qs.append(cur)
        elif line.startswith(("- ", "+ ")) and cur is not None:
            if line.startswith("+ "):
                cur["a"] = len(cur["o"])
            cur["o"].append(line[2:].strip())
        elif line.startswith("= ") and cur is not None:
            cur["e"] = line[2:].strip()
        elif line.strip() and cur is not None and cur["e"]:
            cur["e"] += " " + line.strip()
    for q in qs:
        assert q["a"] >= 0 and len(q["o"]) >= 2 and q["e"], q
    return qs


def podcast_html(src):
    out, words = [], 0
    for block in re.split(r"\n\s*\n", src.strip()):
        block = block.strip()
        if not block:
            continue
        if block.startswith("## "):
            lines = block.split("\n", 1)
            out.append(f"<h3>{e(lines[0][3:].strip())}</h3>")
            if len(lines) > 1 and lines[1].strip():
                words += len(lines[1].split())
                out.append(f"<p>{e(' '.join(lines[1].split()))}</p>")
        else:
            words += len(block.split())
            out.append(f"<p>{e(' '.join(block.split()))}</p>")
    return "\n".join(out), words


def dots(n):
    n = int(n)
    return f'<span class="dots">{"●"*n}<i>{"●"*(5-n)}</i></span>'


def pad_html(spec):
    t = spec["type"]
    head = f'<h2 id="padh">{e(spec.get("h","Today on the pad"))}</h2>'
    title = f'<p class="ptitle">{e(spec["title"])}</p>' if spec.get("title") else ""
    note = f'<p class="note">{e(spec["note"])}</p>' if spec.get("note") else ""
    hot = set(spec.get("hot", []))
    if t == "flow":
        items = "".join(f'<li class="{"hot" if i in hot else ""}"><b>{e(a)}</b>{e(b)}</li>' for i, (a, b) in enumerate(spec["items"]))
        body = f'<ol class="flow" style="--n:{len(spec["items"])}">{items}</ol>'
    elif t == "compare":
        win = spec.get("win", -1)
        ths = "".join(f'<th class="{"win" if i == win else ""}">{e(c)}</th>' for i, c in enumerate(spec["cols"]))
        rows = ""
        for label, cells in spec["rows"]:
            tds = ""
            for c in cells:
                c = str(c)
                if "|" in c:
                    n, sub = c.split("|", 1)
                    tds += f'<td>{dots(n)}<span class="sub">{e(sub)}</span></td>'
                elif c.isdigit():
                    tds += f"<td>{dots(c)}</td>"
                else:
                    tds += f"<td>{e(c)}</td>"
            rows += f"<tr><td>{e(label)}</td>{tds}</tr>"
        body = f'<div class="scroll"><table class="cmp"><thead><tr><th></th>{ths}</tr></thead><tbody>{rows}</tbody></table></div>'
    elif t == "stack":
        body = '<div class="stk">' + "".join(f'<div class="{"hot" if i in hot else ""}"><b>{e(a)}</b><span>{e(b)}</span></div>' for i, (a, b) in enumerate(spec["items"])) + "</div>"
    elif t == "check":
        body = '<ul class="chk">' + "".join(f"<li><span>{inline(x)}</span></li>" for x in spec["items"]) + "</ul>"
    else:
        raise ValueError(t)
    foot = ('<p class="foot">' + e(spec["foot"]) + "</p>") if spec.get("foot") else ""
    return f'<section class="band padband" aria-labelledby="padh"><div class="wrap"><div class="pad">{head}{title}{body}{note}</div>{foot}</div></section>'


def course_map(current):
    cols = []
    for unit in UNITS:
        items = [m for m in MANIFEST if m[4] == unit]
        lis = "".join(f'<li class="{"here" if m[0]==current else ""}"><a href="{m[1]}.html">{e(m[3])}</a></li>' for m in items)
        start = items[0][2] if items[0][2].isdigit() else "1"
        cols.append(f'<div><h4>{e(unit)}</h4><ol start="{start}">{lis}</ol></div>')
    return '<div class="map">' + "".join(cols) + "</div>"


def footer(lid, nxt_title=None, nxt_text=None, nxt_href=None):
    idx = [m[0] for m in MANIFEST].index(lid)
    if nxt_title is None:
        if idx + 1 < len(MANIFEST):
            n = MANIFEST[idx + 1]
            nxt_title, nxt_href = n[3], n[1] + ".html"
        else:
            nxt_title, nxt_href = "Back to the course home", "../index.html"
    lbl = "Up next" if idx + 1 < len(MANIFEST) else "You finished the course"
    txt = f"<p>{e(nxt_text)}</p>" if nxt_text else ""
    return f'<footer class="band next"><div class="wrap"><div><p class="lbl">{lbl}</p><h2><a href="{nxt_href}">{e(nxt_title)}</a></h2>{txt}<p><a href="../index.html" style="color:#f3f1ea">Course home</a></p></div>{course_map(lid)}</div></footer>'


def script_name(m):
    def clean(t):
        t = t.replace("&", " and ").replace("'", "").replace(",", "").replace(":", "")
        return re.sub(r"\s+", " ", re.sub(r"[^A-Za-z0-9 ._-]", "", t)).strip()
    num = m[2]
    prefix = f"{int(num):02d}" if num.isdigit() else num
    return f"{prefix} {clean(m[3])} - podcast script.txt"


def build_lesson(path):
    meta, secs = parse(path)
    lid = meta["id"]
    man = next(m for m in MANIFEST if m[0] == lid)
    labels = [x.strip() for x in meta.get("labels", "Podcast,Study guide,Quiz,Lab").split(",")]
    mins = [int(x) for x in meta["minutes"].split(",")]
    total = sum(mins)
    B = Blocks(lid + "-")
    nc = [0]
    pod, words = podcast_html(secs["PODCAST"])
    script_file = script_name(man)
    mins[0] = max(3, round(words / 140))
    if not meta.get("audio"):
        mins[0] = 20 if lid.startswith("l") else 10
    if meta.get("audio"):
        mins[0] = int(meta.get("audio_minutes", mins[0]))
        pod = (f'<div class="ep" style="background:var(--pane);border:1.5px solid var(--line);border-radius:8px;padding:14px 16px;margin:0 0 24px;max-width:42em">'
               f'<p style="margin:0 0 8px;font:700 15px/1.3 \'Libre Franklin\',system-ui,sans-serif">Episode: {e(meta.get("audio_title", meta["podcast_title"]))} <span style="font-weight:400;color:var(--soft)">(NotebookLM, {mins[0]} min)</span></p>'
               f'<audio controls preload="metadata" src="../assets/audio/{e(meta["audio"])}" style="width:100%"></audio>'
               f'<p class="small" style="margin:8px 0 0">Use the player for speed and skipping.</p></div>\n')
    else:
        pod = ('<div class="ep" style="background:var(--pane);border:1.5px dashed var(--line);border-radius:8px;padding:14px 16px;margin:0 0 24px;max-width:42em">'
               '<p style="margin:0 0 6px;font:700 15px/1.3 \'Libre Franklin\',system-ui,sans-serif">Episode not added yet</p>'
               f'<p class="small" style="margin:0">Generate it in NotebookLM from <code>podcast-scripts/{e(script_file)}</code> in the course repository, then add the audio to this page.</p></div>')
    total = sum(mins)
    guide, toc = add_ids(render_md(secs["GUIDE"], B, nc), "g")
    lab, _ = add_ids(render_md(secs["LAB"], B, nc), "x")
    quiz = parse_quiz(secs["QUIZ"])
    import random
    for qi, q in enumerate(quiz):
        r = random.Random(f"{lid}-{qi}")
        order = list(range(len(q["o"])))
        r.shuffle(order)
        q["o"] = [q["o"][i] for i in order]
        q["a"] = order.index(q["a"])
    pad = json.loads(meta["pad"])
    needs = "".join(f"<li>{inline(x.strip())}</li>" for x in meta.get("lab_needs", "").split(" | ") if x.strip())
    unit_line = meta.get("kicker", f'{man[4]}, lesson {man[2]} of 14')
    keys = ["podcast", "guide", "quiz", "lab"]
    legend = "".join(f'<li><i class="s{i+1}"></i><a href="#{keys[i]}">{e(labels[i])}</a><span>{mins[i]} min</span></li>' for i in range(4))
    bar = "".join(f'<a class="s{i+1}" href="#{keys[i]}" style="flex:{mins[i]}" aria-label="{e(labels[i])}"></a>' for i in range(4))
    nav = "".join(f'<a href="#{keys[i]}" data-sec="{keys[i]}"><span class="ck">✓</span>{e(labels[i])}</a>' for i in range(4))
    toc_html = "<br>".join(f'<a href="#{h}">{e(t)}</a>' for h, t in toc)
    search = meta.get("search") or f"A lesson page from a self-study course on building AI infrastructure for law firms: {meta['title']}. It opens with a diagram on a yellow legal pad, then a podcast script with read-aloud, a study guide, an interactive quiz and a hands-on lab in Claude. It resembles a CLE course module."
    if meta.get("audio"):
        pod_note = "Two-host NotebookLM episode."
        pod_btns = '<div class="stackbtn"><button class="btn pri" id="listen" type="button">Play episode</button><button class="btn" id="stop" type="button" hidden>Stop</button></div><p class="small" id="voicenote">Use the player for speed and skipping.</p>'
    else:
        pod_note = f"About {mins[0]} minutes once generated in NotebookLM."
        pod_btns = ""
    total = sum(mins)
    page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(meta["page_title"])}</title>
<meta name="claude:search" content="{e(search)}">
{FONTS}
<link rel="stylesheet" href="../assets/course.css">
</head>
<body data-lesson="{lid}">
<header class="band top"><div class="wrap">
<p class="crumb"><a href="../index.html">Law Firm AI Infrastructure course</a> &nbsp;/&nbsp; <b>{e(unit_line)}</b></p>
<div class="head"><div><h1>{e(meta["title"])}</h1><p class="lede">{e(meta["lede"])}</p></div>
<div class="budget ui" aria-label="Time budget"><p class="bl"><b>{total}</b>minutes today</p><div class="stackbar">{bar}</div><ul class="legend">{legend}</ul></div></div>
</div></header>
{pad_html(pad)}
<nav class="band secnav" aria-label="Lesson sections"><div class="wrap">{nav}<span class="prog" id="prog">0 of 4 done</span></div></nav>

<section class="band sec" id="podcast" aria-labelledby="podh"><div class="wrap">
<h2 id="podh">{e(labels[0])}: {e(meta["podcast_title"])}</h2>
<p class="point">{e(meta["podcast_point"])}</p>
<div class="cols"><div class="aside">
<p class="big">{mins[0]} min</p><p>{pod_note}</p>
{pod_btns}
<button class="btn done" data-done="podcast" data-name="{e(labels[0].lower())}" aria-pressed="false" type="button">Mark {e(labels[0].lower())} done</button>
</div><div class="main script" id="script">
{pod}
</div></div></div></section>

<section class="band sec" id="guide" aria-labelledby="guideh"><div class="wrap">
<h2 id="guideh">{e(labels[1])}</h2>
<p class="point">{e(meta["guide_point"])}</p>
<div class="cols"><div class="aside">
<p class="big">{mins[1]} min</p><p class="toc">{toc_html}</p>
<button class="btn done" data-done="guide" data-name="{e(labels[1].lower())}" aria-pressed="false" type="button">Mark {e(labels[1].lower())} done</button>
</div><div class="main">
{guide}
</div></div></div></section>

<section class="band sec" id="quiz" aria-labelledby="quizh"><div class="wrap">
<h2 id="quizh">{e(labels[2])}</h2>
<p class="point">{len(quiz)} questions. Each answer explains itself, so a wrong pick is still a lesson.</p>
<div class="cols"><div class="aside">
<p class="score" id="score" aria-live="polite">0<span> / {len(quiz)}</span></p><div class="qmeter"><i id="qbar"></i></div><p id="qcount">0 of {len(quiz)} answered</p>
<div class="stackbtn"><button class="btn" id="qreset" type="button">Start over</button></div>
<button class="btn done" data-done="quiz" data-name="{e(labels[2].lower())}" aria-pressed="false" type="button">Mark {e(labels[2].lower())} done</button>
</div><div class="main" id="quizlist"></div></div></div></section>

<section class="band sec lab" id="lab" aria-labelledby="labh"><div class="wrap">
<h2 id="labh">{e(labels[3])}: {e(meta["lab_title"])}</h2>
<p class="point">{e(meta["lab_point"])}</p>
<div class="cols"><div class="aside">
<p class="big">{mins[3]} min</p><p><b>You need</b></p><ul>{needs}</ul>
<p class="small">Notes you type below are kept in this browser only.</p>
<div class="stackbtn"><button class="btn" id="copynotes" type="button">Copy my notes</button></div>
<button class="btn done" data-done="lab" data-name="{e(labels[3].lower())}" aria-pressed="false" type="button">Mark {e(labels[3].lower())} done</button>
</div><div class="main notes">
{lab}
</div></div></div></section>
{footer(lid, meta.get("next_title"), meta.get("next_text"), meta.get("next_href"))}
<script type="application/json" id="quizdata">{json.dumps(quiz).replace("</", "<\\/")}</script>
<script src="../assets/course.js"></script>
</body>
</html>
'''
    (OUT / f"{man[1]}.html").write_text(page)
    return lid, words, len(quiz)


def patch_lesson1():
    p = OUT / "01-how-llms-work.html"
    s = p.read_text()
    foot = footer("l1", "Prompting for legal work", "How to write instructions that make a model behave like a careful associate, and your first reusable clause-review prompt for Harrow & Pike's corporate group.", "02-prompting-for-legal-work.html")
    foot = foot.replace("<footer", '<style>.map a{color:#f3f1ea}.map li.here a{color:var(--pad)}.next h2 a{color:var(--pad)}</style><footer', 1)
    s = re.sub(r"<footer class=\"band next\">.*?</footer>", lambda m: "", s, flags=re.S)
    s = re.sub(r"<style>\.map a\{.*?</style>", "", s, flags=re.S)
    s = s.replace("<script>\n{", foot + "\n\n<script>\n{", 1)
    s = s.replace('<p class="crumb">Law Firm AI Infrastructure course &nbsp;/&nbsp;', '<p class="crumb"><a href="../index.html" style="color:inherit">Law Firm AI Infrastructure course</a> &nbsp;/&nbsp;', 1)
    p.write_text(s)


def build_home():
    cards = []
    for unit in UNITS:
        items = [m for m in MANIFEST if m[4] == unit]
        lis = "".join(f'<a class="lc" href="lessons/{m[1]}.html" data-lprog="{m[0]}"><span class="num">{e(m[2])}</span><span class="tt">{e(m[3])}</span><span class="pb"><i></i></span><span class="pl">Not started</span></a>' for m in items)
        cards.append(f'<div class="unit"><h3>{e(unit)}</h3><div class="lcs">{lis}</div></div>')
    stack = pad_html({"type": "stack", "h": "What you will be able to design", "title": "A law firm's AI environment, from the model up to the people who use it", "items": [
        ["People and governance", "AI policy, client consent, training, supervision and an AI committee (Lessons 12, 14)"],
        ["Workflows", "Skills and agents for contract review, diligence and handbook audits (Lessons 8, 9)"],
        ["Context layer", "Projects, instructions, retrieval and connectors that hand the model the right facts (Lessons 3, 7, 10)"],
        ["Data lake", "iManage and Microsoft 365, organized by matter with permissions and ethical walls (Lesson 11)"],
        ["Models", "Claude, GPT, Gemini or open-weight models, chosen and tested for the work (Lessons 1, 4, 5, 13)"]], "hot": [2],
        "note": "The model is the smallest decision. The layers above it are the job."})
    page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Law Firm AI Course</title>
<meta name="claude:search" content="Home page of a self-study course on designing and building AI infrastructure for law firms, with fourteen lessons and a five-session build sprint. Each lesson has a podcast script, study guide, quiz and hands-on lab in Claude. The page shows a yellow legal-pad diagram of the firm AI stack and a course map with progress bars. It resembles an online course catalog or CLE program.">
{FONTS}
<link rel="stylesheet" href="assets/course.css">
<style>
.unit h3{{font:800 20px/1.2 "Libre Franklin",system-ui,sans-serif;margin:0 0 10px}}
.units{{display:grid;gap:28px}}
.lcs{{display:grid;grid-template-columns:repeat(auto-fill,minmax(15em,1fr));gap:10px}}
.lc{{display:grid;grid-template-columns:auto minmax(0,1fr);gap:4px 12px;align-items:start;padding:14px;border:1.5px solid var(--line);border-radius:8px;color:var(--ink);text-decoration:none;font:400 15px/1.35 "Libre Franklin",system-ui,sans-serif;min-height:92px}}
.lc:hover{{border-color:var(--ink)}}
.lc .num{{grid-row:span 3;font:800 26px/1 "Libre Franklin",system-ui,sans-serif;color:var(--blue);min-width:1.6em}}
.lc .tt{{font-weight:600;font-size:16px}}
.lc .pb{{height:6px;background:var(--pane);border-radius:3px;overflow:hidden;margin-top:6px}}
.lc .pb i{{display:block;height:100%;width:var(--p,0%);background:var(--blue)}}
.lc .pl{{font-size:13px;color:var(--soft)}}
.lc.full{{border-color:var(--blue)}}
.how{{display:grid;grid-template-columns:repeat(auto-fit,minmax(16em,1fr));gap:20px 36px}}
.how h3{{font:700 18px/1.25 "Libre Franklin",system-ui,sans-serif;margin:0 0 6px}}
.how p{{margin:0;font-size:16px}}
.sechead{{font:800 clamp(26px,3vw,34px)/1.1 "Libre Franklin",system-ui,sans-serif;letter-spacing:-.02em;margin:0 0 18px}}
</style>
</head>
<body data-lesson="home">
<header class="band top"><div class="wrap"><div class="head"><div>
<p class="crumb"><b>Self-study course, 14 lessons and a 5-session build sprint</b></p>
<h1>Law firm AI infrastructure</h1>
<p class="lede">From how a model predicts its next word to a working environment for a 650-lawyer firm: agents, skills, connectors and a governed document store, built on Claude.</p>
</div><div class="budget ui"><p class="bl"><b>~14</b>hours in total</p><p id="totalprog" style="margin:0;color:var(--soft)">0 of 19 sessions complete</p></div></div></div></header>
{stack}
<section class="band sec"><div class="wrap"><h2 class="sechead">Course map</h2><div class="units">{"".join(cards)}</div></div></section>
<section class="band sec"><div class="wrap"><h2 class="sechead">How the course works</h2><div class="how">
<div><h3>Every session has four parts</h3><p>A podcast script you can read or have your device read aloud, a study guide, a scored quiz and a hands-on lab. Lab-heavy sessions get shorter podcasts.</p></div>
<div><h3>One fictional firm throughout</h3><p>Harrow &amp; Pike LLP: about 650 attorneys, Microsoft 365 and iManage, with corporate and labor and employment practices. Every lab builds part of its environment.</p></div>
<div><h3>Synthetic documents only</h3><p>Lab files are invented for the course. Get them by cloning the course repository (the <code>lab-files/harrow-pike</code> folder) or unzipping the lab files download. Never put real client material into a consumer AI account.</p></div>
<div><h3>Progress stays in your browser</h3><p>Section checkmarks, quiz answers and lab notes are saved on this device. Use each lab's Copy my notes button to keep them elsewhere.</p></div>
</div></div></section>
<footer class="band next"><div class="wrap"><div><p class="lbl">Start here</p><h2><a href="lessons/01-how-llms-work.html">Lesson 1: How LLMs work</a></h2><p>Watch a model choose its next word, then break Claude on purpose.</p></div><div><p class="lbl" style="margin-bottom:8px">Sources and freshness</p><p>Product details and market facts were checked in December 2026. AI products change monthly; each lesson lists its sources so you can re-verify before advising a client.</p></div></div></footer>
<script src="assets/course.js"></script>
</body>
</html>
'''
    (ROOT / "index.html").write_text(page)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for p in sorted(SRC.glob("*.md")):
        lid, w, q = build_lesson(p)
        print(f"{lid:4} {w:5} words  {q:2} quiz")
    patch_lesson1()
    build_home()
    print("home built")
