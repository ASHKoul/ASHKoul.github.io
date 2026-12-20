"""Synchronize confirmed LiU and Crossref publications. No third-party dependencies."""
import datetime as dt
import hashlib
import html
import json
import re
import time
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import quote

DATA = Path("_data/papers.json")
ORCID = "0000-0001-6907-1323"
PROFILE = "https://liu.se/en/employee/ashko26"
CROSSREF = "https://api.crossref.org/works"
TYPES = {"journal-article": "Journal Papers", "proceedings-article": "Conference Papers",
         "dissertation": "Theses", "posted-content": "Preprints"}


def get(url):
    for attempt in range(3):
        try:
            with urlopen(Request(url, headers={"User-Agent": "ASHKoul-publications/1.0 (https://ashkoul.github.io/)"}), timeout=30) as r:
                return r.read().decode("utf8")
        except OSError:
            if attempt == 2:
                raise
            time.sleep(3 * (attempt + 1))


def plain(value):
    return " ".join(html.unescape(re.sub("<[^>]+>", "", value)).split())


def norm(value):
    return "".join(c for c in value.casefold() if c.isalnum())


def scene(title):
    topic = "signal"
    for word, name in [("multipath","echo"), ("tracking","track"), ("localization","range"),
                       ("synchronization","clock"), ("sonar","echo")]:
        if word in title.lower():
            topic = name
            break
    return "auto-" + topic + "-" + hashlib.sha256(title.encode()).hexdigest()[:8]


def profile_rows(page):
    rows = re.findall(r'<p class="publication-list__item">(.*?)</p>', page, re.S)
    if not rows or "Ashwani Koul" not in page:
        raise ValueError("LiU publication markup changed")
    for row in rows:
        doi = re.search(r'href="https://doi.org/(10\.[^" ]+)"', row)
        arxiv = re.search(r'href="https://arxiv.org/abs/(\d{4}\.\d{4,5})', row)
        yield plain(row), doi[1] if doi else "", arxiv[1] if arxiv else ""


class Review(Exception):
    """Stop the batch without sending candidate data to GitHub."""


def require(condition):
    if not condition:
        raise Review()


def safe(value):
    from check_public import check
    try:
        check(value, True)
    except ValueError:
        raise Review() from None
    require(isinstance(value, str) and 0 < len(value) <= 400)
    require(all(c.isalpha() or c.isdecimal() or c in " .,;:()'’–—-‐/&+" for c in value))
    require(not re.search(r"(?i)www\.|https?:|\b\w+\.\w{2,}\b|(?:\d[ .()-]*){7}|private|confidential|withdrawn|retracted|embargo|password|token", value))
    return value


def check_sources(text, title, authors, year):
    safe(title)
    require(0 < len(authors) <= 40 and authors.count("Ashwani Koul") == 1)
    for name in authors:
        safe(name)
        require(len(name) <= 100 and all(c.isalpha() or c in " .-'’" for c in name))
    prefix = ", ".join(authors + [title])
    require(text.casefold().startswith(prefix.casefold()))
    suffix = text[len(prefix):]
    require(suffix.startswith((", ", " (")) and f"({year})" in suffix)
    return suffix


def preprint(arxiv):
    page = get("https://arxiv.org/abs/" + arxiv)
    require("withdrawn" not in page.lower())
    fields = re.findall(r'<meta\s+name="citation_(title|author|date)"\s+content="([^"]+)"', page)
    authors = [" ".join(reversed(plain(v).split(", ", 1))) for k,v in fields if k=="author"]
    title = next(plain(v) for k,v in fields if k=="title")
    date = dt.datetime.strptime(next(v for k,v in fields if k=="date"), "%Y/%m/%d").date()
    require(date.strftime("%y%m") == arxiv[:4])
    return title, authors, list(date.timetuple()[:3])


def records():
    rows = list(profile_rows(get(PROFILE)))
    for text, doi, arxiv in rows:
        if not doi and not arxiv:
            require(not re.search(r"\(20(?:2[6-9]|[3-9]\d)\)",text))
            continue
        if not doi:
            title, authors, date = preprint(arxiv)
            check_sources(text, title, authors, date[0])
            yield date, title, authors, "Preprints", "arXiv:"+arxiv, "", arxiv
            continue
        require(re.fullmatch(r"10\.\d{4,9}/[A-Za-z0-9._()-]{1,140}", doi))
        w = json.loads(get(CROSSREF+"/"+quote(doi)))["message"]
        require(w["DOI"].casefold() == doi.casefold() and not w.get("update-to"))
        title = w["title"][0]
        authors = [a["given"]+" "+a["family"] for a in w["author"]]
        date = w["published"]["date-parts"][0]
        suffix = check_sources(text, title, authors, date[0])
        owner = w["author"][authors.index("Ashwani Koul")]
        require(owner.get("ORCID", "https://orcid.org/"+ORCID).split("/")[-1] == ORCID)
        category = TYPES.get(w["type"])
        venue = (w.get("container-title") or [w.get("publisher", "")])[0]
        thesis = re.search(r"Licentiate Thesis \d+", suffix)
        if w["type"] in ("monograph","dissertation") and thesis:
            category = "Theses"
            venue = thesis[0]+", "+w["publisher"]
        require(category and category != "Preprints")
        if date[0] >= 2026:
            # A venue must be supported by both records. Normalize annual meeting labels.
            def canonical(v):
                return norm(re.sub(r"\b(?:20\d\d|proceedings of the|\(FUSION\))\b", "", v, flags=re.I))
            require(canonical(safe(venue).replace("(FUSION)", "")) in canonical(suffix))
        yield date,title,authors,category,venue,doi,arxiv


def sync(papers, candidates):
    from difflib import SequenceMatcher
    result = list(papers)
    changed = set()
    for date,title,authors,category,venue,doi,arxiv in sorted(candidates, key=lambda x:x[0]):
        if date[0] < 2026:
            continue
        require(1 <= len(date) <= 3 and dt.date(*(date+[1]*(3-len(date)))) <= dt.date.today())
        links = []
        if doi:
            links.append({"label":"DOI","url":"https://doi.org/"+doi})
        if arxiv:
            links.append({"label":"arXiv","url":"https://arxiv.org/abs/"+arxiv})
        require(links)
        matched = [p for p in result if norm(p["title"])==norm(title) or
                   any(a["url"].lower()==b["url"].lower() for a in links for b in p["links"])]
        require(len(matched)<=1)
        previous = matched[0] if matched else None
        if previous:
            require(previous["title"].casefold()==title.casefold())
            existing = plain(previous["authors"]).replace(", and ", ", ")
            require(existing == ", ".join(authors))
            if category=="Preprints" or previous["category"]!="Preprints":
                require(any(a["url"].casefold()==links[0]["url"].casefold() for a in previous["links"]))
                require(category=="Preprints" or category==previous["category"])
                continue
            require(arxiv and any(a["url"]=="https://arxiv.org/abs/"+arxiv for a in previous["links"]))
            links.extend(a for a in previous["links"] if a not in links and a["url"]=="https://arxiv.org/pdf/"+arxiv)
            links.extend(a for a in previous["links"] if a["label"]=="GitHub")
            result.remove(previous)
        else:
            require(all(SequenceMatcher(None,norm(title),norm(p["title"])).ratio()<.85 for p in result))
            require(not scene(title).startswith("auto-signal-"))
        if doi and arxiv:
            alt_title, alt_authors, _ = preprint(arxiv)
            require(alt_title.casefold()==title.casefold() and alt_authors==authors)
        require(norm(title) not in changed)
        changed.add(norm(title))
        names=[html.escape(a) if a!="Ashwani Koul" else "<strong>Ashwani Koul</strong>" for a in authors]
        result.insert(0,dict(scene=previous["scene"] if previous else scene(title),category=category,
                             title=title,authors=", ".join(names),venue=f"{venue}, {date[0]}.",links=links))
    return result


if __name__=="__main__":
    try:
        papers=json.loads(DATA.read_text(encoding="utf8"))
        updated=sync(papers,records())
        if papers!=updated:
            from check_public import check
            output=json.dumps(updated,ensure_ascii=False,indent=2)+"\n"
            check(output, True)
            DATA.write_text(output,encoding="utf8")
            print("Verified publication changes ready for validation.")
        else:
            print("No changes.")
    except Review:
        raise SystemExit("Private review required. No records written.") from None
    except Exception:
        raise SystemExit("Source or validation failure. No publication authorized.") from None
