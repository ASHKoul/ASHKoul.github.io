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


def records():
    rows = list(profile_rows(get(PROFILE)))
    works = json.loads(get(CROSSREF + "?filter=orcid:" + ORCID + "&rows=100&sort=published&order=desc"))["message"]["items"]
    index = {w["DOI"].lower(): w for w in works
             if any(a.get("ORCID","").endswith(ORCID) and a.get("family","").lower()=="koul" for a in w.get("author",[]))}
    seen = set()
    for text, doi, arxiv in rows + [("", key, "") for key in index]:
        if not doi:
            if arxiv:
                prefix = text.split(" (20")[0]
                parts = prefix.split(", ")
                if len(parts)<2 or "Ashwani Koul" not in parts[:-1]:
                    print("Review arXiv", arxiv)
                    continue
                page = get("https://arxiv.org/abs/" + arxiv)
                fields = re.findall(r'<meta\s+name="citation_(title|author)"\s+content="([^"]+)"',page)
                authors = [plain(v) for k,v in fields if k=="author"]
                title = next((plain(v) for k,v in fields if k=="title"),"")
                if not title or norm(title) not in norm(text) or not any(norm(a) in ("ashwanikoul","koulashwani") for a in authors):
                    print("Review arXiv", arxiv)
                    continue
                yield [2000+int(arxiv[:2]),int(arxiv[2:4])], title, authors, "Preprints", "arXiv:"+arxiv, "", arxiv
            continue
        if doi.lower() in seen:
            continue
        seen.add(doi.lower())
        w = index.get(doi.lower()) or json.loads(get(CROSSREF+"/"+quote(doi)))["message"]
        title = plain(w["title"][0])
        authors = [" ".join([a.get("given",""),a.get("family","")]).strip() for a in w.get("author",[])]
        if (w["DOI"].lower()!=doi.lower() or not title or (text and norm(title) not in norm(text))
                or not any(norm(a) in ("ashwanikoul","akoul") for a in authors)):
            print("Review metadata",doi)
            continue
        category = TYPES.get(w["type"])
        if w["type"]=="monograph" and "Thesis" in text:
            category="Theses"
        if not category:
            print("Review type",doi)
            continue
        venue = plain((w.get("container-title") or [w.get("publisher","")])[0])
        thesis = re.search(r"Licentiate Thesis \d+",text)
        if thesis:
            venue = thesis[0]+", "+plain(w["publisher"])
        yield w["published"]["date-parts"][0], title, authors, category, venue, doi, arxiv


def sync(papers, candidates):
    new = []
    for date,title,authors,category,venue,doi,arxiv in sorted(candidates,key=lambda x:x[0], reverse=True):
        if date[0]<2026 or tuple(date)>dt.date.today().timetuple()[:3]:
            continue
        links = []
        if doi:
            links.append({"label":"DOI","url":"https://doi.org/"+doi})
        if arxiv:
            links.append({"label":"arXiv","url":"https://arxiv.org/abs/"+arxiv})
        if not links or not venue or not all(authors):
            continue
        matched = [p for p in papers+new if norm(p["title"])==norm(title) or
                   any(a["url"].lower()==b["url"].lower() for a in links for b in p["links"])]
        if len(matched)>1:
            print("Ambiguous",title)
            continue
        previous = matched[0] if matched else None
        if previous:
            if previous["category"]!="Preprints" or category=="Preprints":
                continue
            if norm(previous["title"])!=norm(title) and not arxiv:
                continue
            links.extend(a for a in previous["links"] if a not in links and "arxiv.org/" in a["url"])
        names = [html.escape(a) if norm(a) not in ("ashwanikoul","akoul","koulashwani") else "<strong>Ashwani Koul</strong>" for a in authors]
        entry = dict(scene=previous["scene"] if previous else scene(title), category=category,title=title,
                     authors=", ".join(names),venue=f"{venue}, {date[0]}.",links=links)
        if previous:
            if previous in papers:
                papers.remove(previous)
            else:
                new.remove(previous)
        new.append(entry)
        print("Verified",title,links[0]["url"])
    return new+papers


if __name__=="__main__":
    papers=json.loads(DATA.read_text(encoding="utf8"))
    before=json.dumps(papers)
    updated=sync(papers,records())
    if before!=json.dumps(updated):
        DATA.write_text(json.dumps(updated,ensure_ascii=False,indent=2)+"\n",encoding="utf8")
    else:
        print("No changes")
