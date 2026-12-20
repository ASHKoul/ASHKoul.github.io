const assert = require("node:assert/strict");
const { frame, caption } = require("../assets/js/paper-scenes.js");
const papers = require("../_data/papers.json");
const scenes = new Set(),
  titles = new Set(),
  urls = new Set(),
  drawings = new Set();
assert(papers.length);
for (const p of papers) {
  assert.deepEqual(Object.keys(p).sort(), ["authors", "category", "links", "scene", "title", "venue"]);
  for (const field of [p.authors, p.title, p.venue]) {
    assert(typeof field === "string" && !/@|https?:|[{}]|[\x00-\x1f]|(?:\d[ .()-]*){8}/i.test(field.replace(/arXiv:\d{4}\.\d{4,5}/gi, "")));
  }
  const key = p.scene;
  assert(/^[a-z][a-z0-9-]*$/.test(key) && !scenes.has(key) && caption(key), key);
  scenes.add(key);
  assert(["Preprints", "Journal Papers", "Conference Papers", "Theses"].includes(p.category));
  assert(p.authors && p.title && p.links.length && p.venue);
  assert(!/<(?!\/?(?:strong|sup)>)/i.test(p.authors));
  const title = p.title.toLowerCase().replace(/\W/g, "");
  assert(!titles.has(title), title);
  titles.add(title);
  for (const link of p.links) {
    assert.deepEqual(Object.keys(link).sort(), ["label", "url"]);
    if (link.label === "GitHub") {
      assert(["channel", "echo"].includes(key));
      assert(link.url === "https://github.com/ASHKoul/Bcg_SLRT");
      assert(p.links.indexOf(link) > 0 && p.links.filter((a) => a.label === "GitHub").length === 1);
      continue;
    }
    assert(/^[a-zA-Z0-9 -]{1,30}$/.test(link.label));
    assert(
      /^https:\/\/(?:doi\.org\/10\.\d{4,9}\/[a-z0-9._()-]+|arxiv\.org\/(?:abs|pdf)\/\d{4}\.\d{4,5}|ieeexplore\.ieee\.org\/document\/\d+|www\.isca-archive\.org\/[a-z0-9_]+\/[a-z0-9_]+\.html)$/i.test(
        link.url
      )
    );
    const url = new URL(link.url);
    assert(link.label && url.protocol === "https:" && !urls.has(url.href), link.url);
    urls.add(url.href);
  }
  const frames = [0, 0.25, 0.5, 0.75, 1].map((t) => frame(key, t));
  assert(
    frames.every((f) => f.includes("<") && !/NaN|undefined|Infinity/.test(f)),
    key
  );
  assert(new Set(frames).size > 1 && !drawings.has(frames.join("")), key);
  drawings.add(frames.join(""));
}
console.log(papers.length + " records and distinct animated scenes passed");
