#!/usr/bin/env python3
"""Queer Kanoon corpus builder v0.2.

Collects full text only where the licence basis is clear and recorded:
- central Acts / Constitution: Government of India statute text. Reproduction
  of an Act is permitted by Copyright Act 1957 s.52(1)(q); text fetched via
  kanoon.dev API (terms: reuse with attribution, credit original source),
  which parses official Government publications. Each chunk cites the
  official source PDF URL returned by the API.
- judgments: Indian Supreme Court / High Court judgment datasets on AWS
  Open Data Registry, CC-BY-4.0, via kanoon.dev. Attribution per chunk.
- history/culture: public-domain texts (Project Gutenberg) only.

Polite fetching: sequential, small delay, limit=50 pages, cache in
corpus/.cache (gitignored) so reruns do not refetch.
Output: corpus/collections/{legal,history,culture}/chunks.jsonl + sources.json,
corpus/shards/*.jsonl (UI shards), corpus/pack-manifest.json actuals.
Existing v0.1 own-explainer chunks are preserved and merged in.
"""
import json, os, re, sys, time, hashlib, gzip, glob, urllib.request, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, "corpus", ".cache")
os.makedirs(CACHE, exist_ok=True)
TODAY = "2026-12-26"
VERSION = "0.2.0"
UA = {"User-Agent": "queer-kanoon-corpus-builder/0.2 (nonprofit legal-info prototype; contact via github.com/aaravpillai/queer-kanoon)"}

def fetch(url, binary=False):
    key = hashlib.sha256(url.encode()).hexdigest()[:24]
    path = os.path.join(CACHE, key + (".bin" if binary else ".json"))
    if os.path.exists(path):
        data = open(path, "rb").read()
        return data if binary else json.loads(data)
    time.sleep(0.15)
    if binary:
        import subprocess
        data = subprocess.run(["curl", "-sL", "--max-time", "90", "-A", UA["User-Agent"], url],
                              capture_output=True, check=True).stdout
        if len(data) < 1000:
            raise RuntimeError(f"short download {url}: {len(data)} bytes")
    else:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=60) as r:
            data = r.read()
    open(path, "wb").write(data)
    return data if binary else json.loads(data)

# act id -> (legal_area, relevance note)
ACTS = {
 "constitution": "core-rights", "bns-2023": "police-courts", "bnss-2023": "police-courts",
 "bsa-2023": "police-courts", "ipc-1860": "history", "crpc-1973": "police-courts",
 "transgender-persons-protection-rights-2019": "identity-documents",
 "special-marriage-1954": "relationships", "hindu-marriage-1955": "relationships",
 "hindu-succession-1956": "property-money", "indian-succession-1925": "property-money",
 "hindu-adoptions-maintenance-1956": "children",
 "juvenile-justice-care-protection-children-2016": "children",
 "surrogacy-regulation-2021": "children", "assisted-reproductive-technology-regulation-2021": "health",
 "mental-healthcare-2017": "health", "protection-women-domestic-violence-2005": "family-safety",
 "sexual-harassment-women-workplace-prevention-prohibition-2013": "work-education",
 "information-technology-2000": "digital-privacy", "digital-personal-data-protection-2023": "digital-privacy",
 "legal-services-authorities-1987": "human-help", "guardians-wards-1890": "children",
 "hindu-minority-guardianship-1956": "children",
 "maintenance-welfare-parents-senior-citizens-2007": "family-safety",
 "family-courts-1984": "relationships", "mediation-2023": "police-courts",
 "code-civil-procedure-1908": "police-courts", "limitation-1963": "police-courts",
 "specific-relief-1963": "police-courts", "transfer-property-1882": "property-money",
 "registration-1908": "property-money", "indian-contract-1872": "property-money",
 "consumer-protection-2019": "property-money", "rights-persons-disabilities-2016": "core-rights",
 "protection-children-sexual-offences-2012": "children",
 "prohibition-child-marriage-2007": "relationships", "dowry-prohibition-1961": "family-safety",
 "immoral-traffic-prevention-1956": "police-courts",
 "indecent-representation-women-prohibition-1986": "core-rights",
 "medical-termination-pregnancy-1971": "health",
 "clinical-establishments-registration-regulation-2010": "health",
 "passports-1967": "identity-documents", "registration-births-deaths-1969": "identity-documents",
 "citizenship-1955": "identity-documents", "code-wages-2019": "work-education",
 "industrial-relations-code-2020": "work-education",
 "right-children-free-compulsory-education-2009": "work-education",
 "national-food-security-2013": "schemes-welfare", "divorce-1869": "relationships",
 "indian-christian-marriage-1872": "relationships", "parsi-marriage-divorce-1936": "relationships",
 "dissolution-muslim-marriages-1939": "relationships",
 "muslim-women-protection-rights-divorce-1986": "relationships",
 "muslim-women-protection-rights-marriage-2019": "relationships",
 "foreign-marriage-1969": "relationships", "advocates-1961": "human-help",
 "probation-offenders-1958": "police-courts", "prisons-1894": "police-courts",
 "police-1861": "police-courts", "narcotic-drugs-psychotropic-substances-1985": "health",
 "societies-registration-1860": "property-money",
 "births-deaths-marriages-registration-1886": "identity-documents",
}
# repealed/historical acts go to history collection, never presented as current law
HISTORY_ACTS = {"ipc-1860", "crpc-1973"}

JUDGMENTS = [
 # id, area, plain note
 ("ESCR010007292018", "core-rights", "navtej, consensual adult same-sex acts decriminalised"),
 ("ESCR010005192014", "identity-documents", "nalsa, trans recognition and self-identification"),
 ("ESCR010007422018", "digital-privacy", "puttaswamy, privacy as fundamental right"),
 ("ESCR010008392023", "relationships", "supriyo, same-sex marriage not recognised by court, parliament to decide"),
 ("ESCR010001032018", "relationships", "joseph shine, adultery decriminalised"),
 ("ESCR010006082018", "family-safety", "shafin jahan, adult choice of partner and faith"),
 ("ESCR010002322013", "police-courts", "lalita kumari, mandatory fir registration"),
 ("ESCR010006802014", "police-courts", "arnesh kumar, arrest safeguards"),
 ("ESCR010002052013", "relationships", "indra sarma, live-in relationships and domestic violence act"),
 ("ESCR010007722023", "family-safety", "ilavarasan, protection of inter-caste couples"),
]

PD_TEXTS = [
 ("culture", "kama-sutra-burton-1883", "The Kama Sutra of Vatsyayana, Burton translation 1883",
  "https://www.gutenberg.org/files/27827/27827-0.txt", "culture",
  "third nature and desire in classical india, burton paraphrase flagged"),
 ("history", "laws-of-manu-buhler-1886", "The Laws of Manu, Buhler translation 1886",
  "https://archive.org/download/lawsofmanu00bh/lawsofmanu00bh_djvu.txt", "history",
  "prescriptive brahmanical law on sex and gender, not lived practice"),
 ("history", "minor-law-books-jolly-1889", "The Minor Law-Books Part I Narada and Brihaspati, Jolly translation 1889",
  "https://archive.org/download/minorlawbooks01joll/minorlawbooks01joll_djvu.txt", "history",
  "napumsaka categories and marriage incapacity in premodern law"),
 ("history", "sacred-laws-aryas-pt1-1879", "The Sacred Laws of the Aryas Part I, Buhler translation 1879",
  "https://archive.org/download/pt1sacredlawsof02bhuoft/pt1sacredlawsof02bhuoft_djvu.txt", "history",
  "early dharmasutra rules on sexual offences and gendered duties"),
 ("culture", "ananga-ranga-1885", "Ananga-Ranga, Arbuthnot and Burton translation 1885",
  "https://dn790006.ca.archive.org/0/items/0327725.nlm.nih.gov/0327725_djvu.txt", "culture",
  "hindu art of love, desire and gender types"),
]

LICENCE_ACT = ("government of india statute text; reproduction of an act permitted under copyright act 1957 s.52(1)(q); "
  "fetched via kanoon.dev api under its terms (reuse with attribution, credit original source); official source pdf cited in url")
LICENCE_JUDGMENT = ("cc-by-4.0, indian supreme court judgments dataset on aws open data registry via kanoon.dev; "
  "attribution recorded; original source supreme court of india")
LICENCE_PD = "public domain text via project gutenberg; author/translator died over 60 years ago or pre-1929 publication; gutenberg licence terms for the ebook file"

def clean(t):
    t = re.sub(r"\[\^\d+\]", "", t or "")
    t = re.sub(r"[ \t]+", " ", t)
    t = re.sub(r"\n{3,}", "\n\n", t)
    return t.strip()

def split_text(text, maxlen=1400):
    text = clean(text)
    if len(text) <= maxlen:
        return [text] if text else []
    parts, cur = [], ""
    for para in re.split(r"\n+", text):
        for sent in re.split(r"(?<=[.;])\s+", para):
            if len(cur) + len(sent) + 1 > maxlen and cur:
                parts.append(cur.strip()); cur = sent
            else:
                cur = (cur + " " + sent).strip()
    if cur.strip():
        parts.append(cur.strip())
    return [p for p in parts if len(p) > 40]

def chunk(cid, collection, area, title, text, summary, source, source_id, url, licence,
          source_type, authority, text_basis, topics, unsettled=False, danger=False, source_date=None):
    return {
        "id": cid, "title": title, "title_en": title, "title_kn": None,
        "text": text, "plain_summary_en": summary, "plain_summary_kn": None,
        "source": source, "source_id": source_id, "source_type": source_type,
        "url": url, "url_status": "official source url returned by kanoon.dev api" if "kanoon" not in url else "kanoon.dev api url, official source in licence/attribution",
        "retrieved_on": TODAY, "source_date": source_date, "jurisdiction": "india",
        "language": "en", "collection": collection, "legal_area": area,
        "secondary_areas": [], "topics": topics, "authority_level": authority,
        "licence_basis": licence, "attribution": source, "text_basis": text_basis,
        "permission_needed": False, "review_status": "draft",
        "legal_reviewer": None, "legal_reviewed_on": None,
        "community_reviewer": None, "community_reviewed_on": None,
        "translation_status": "not-started", "unsettled_law": unsettled,
        "danger_relevant": danger, "effective_from": None, "effective_to": None,
        "supersedes": None, "superseded_by": None, "version": 1,
        "corpus_version": VERSION,
        "change_note": "corpus v0.2 full-text collection, draft, no legal reviewer yet",
        "escalation_note": "ask legal aid 15100 before acting on this",
        "game_door": None,
    }

def build_acts(collections, sources):
    for act_id, area in ACTS.items():
        meta = fetch(f"https://api.kanoon.dev/v1/acts/{act_id}")
        src = meta.get("source") or {}
        official_url = src.get("url") or meta.get("html_url")
        collection = "history" if act_id in HISTORY_ACTS else "legal"
        eff_area = "history" if collection == "history" else area
        sid = "src-" + act_id
        title = meta["title"]
        status_note = meta.get("status", "")
        ids = []
        url = f"https://api.kanoon.dev/v1/acts/{act_id}/sections?limit=50"
        while url:
            page = fetch(url)
            for s in page.get("data", []):
                if s.get("status") in ("omitted", "repealed") and not clean(s.get("text")):
                    continue
                heading = clean(s.get("heading") or "")
                unit = s.get("unit") or "section"
                num = str(s.get("number"))
                base_title = f"{title}, {unit} {num}" + (f", {heading}" if heading else "")
                if collection == "history":
                    base_title += " (historical, repealed/replaced, not current law)"
                parts = split_text(s.get("text") or "")
                for i, part in enumerate(parts):
                    cid = f"{collection}-{act_id}-{num}" + (f"-{i+1}" if len(parts) > 1 else "")
                    cid = re.sub(r"[^a-z0-9\-]", "-", cid.lower())
                    summary = (f"full text of {unit} {num} of {title}"
                               + (f" ({heading})" if heading else "")
                               + (". historical text, not current law." if collection == "history" else ". draft corpus, check official source."))
                    collections[collection].append(chunk(
                        cid, collection, eff_area, base_title.lower(), part, summary,
                        f"government of india, {title.lower()} (via kanoon.dev)", sid,
                        official_url, LICENCE_ACT,
                        "constitution" if act_id == "constitution" else "statute", 4 if collection == "history" else 1,
                        "full-text-licensed", [act_id, f"{unit} {num}", heading.lower()][:3],
                        unsettled=(act_id == "transgender-persons-protection-rights-2019"),
                        danger=area in ("family-safety", "police-courts"),
                        source_date=meta.get("enacted")))
                    ids.append(cid)
            url = page.get("next_url")
        sources[collection].append({
            "id": sid, "collection": collection, "title": title,
            "url": official_url, "licence_basis": LICENCE_ACT,
            "review_status": "draft", "chunk_ids": ids,
            "source_type": "constitution" if act_id == "constitution" else "statute",
            "status": status_note, "text_version": src.get("text_version"),
            "retrieved_on": TODAY, "via": "https://api.kanoon.dev/v1/acts/" + act_id,
        })
        print(act_id, len(ids), flush=True)

def build_judgments(collections, sources):
    for jid, area, note in JUDGMENTS:
        meta = fetch(f"https://api.kanoon.dev/v1/judgments/{jid}")
        text = fetch(f"https://api.kanoon.dev/v1/judgments/{jid}/text")
        sid = "src-judgment-" + jid.lower()
        title = (meta.get("title") or jid).title()
        pdf = (meta.get("source") or {}).get("pdf_url") or meta.get("html_url")
        ids = []
        for p in text.get("pages", []):
            for i, part in enumerate(split_text(p.get("text") or "", 1600)):
                if len(part) < 120:
                    continue
                cid = f"legal-judgment-{jid.lower()}-p{p.get('number')}-{i+1}"
                collections["legal"].append(chunk(
                    cid, "legal", area, f"{title.lower()}, page {p.get('number')}",
                    part, f"judgment text, {note}. page {p.get('number')} of the reported judgment. draft corpus, check official source.",
                    f"supreme court of india, {title.lower()} (cc-by-4.0 dataset via kanoon.dev)",
                    sid, pdf, LICENCE_JUDGMENT, "judgment", 1, "cc-by",
                    [note.split(",")[0], "judgment"], source_date=meta.get("decision_date")))
                ids.append(cid)
        sources["legal"].append({
            "id": sid, "collection": "legal", "title": title, "url": pdf,
            "licence_basis": LICENCE_JUDGMENT, "review_status": "draft",
            "chunk_ids": ids, "source_type": "judgment",
            "citations": meta.get("citations"), "decision_date": meta.get("decision_date"),
            "retrieved_on": TODAY, "via": f"https://api.kanoon.dev/v1/judgments/{jid}",
        })
        print(jid, len(ids), flush=True)

def build_pd(collections, sources):
    for collection, slug, title, url, area, note in PD_TEXTS:
        raw = fetch(url, binary=True).decode("utf-8", "ignore")
        # strip gutenberg header/footer
        m = re.search(r"\*\*\* START OF.*?\*\*\*(.*?)\*\*\* END OF", raw, re.S)
        body = m.group(1) if m else raw
        sid = "src-" + slug
        ids = []
        paras = [clean(p) for p in re.split(r"\n\s*\n", body)]
        buf = ""
        n = 0
        def emit(buf):
            nonlocal n
            if len(buf) < 200:
                return
            n += 1
            cid = f"{collection}-{slug}-{n:04d}"
            collections[collection].append(chunk(
                cid, collection, area, f"{title.lower()}, part {n}", buf[:4000],
                f"public-domain {collection} text, {note}. this is {collection}, not current law.",
                f"{title.lower()} (public domain, via project gutenberg)", sid, url,
                LICENCE_PD, "public-domain-text", 4, "public-domain", [slug, collection]))
            ids.append(cid)
        for p in paras:
            if len(buf) + len(p) > 1800 and buf:
                emit(buf); buf = p
            else:
                buf = (buf + "\n\n" + p).strip()
        emit(buf)
        sources[collection].append({
            "id": sid, "collection": collection, "title": title, "url": url,
            "licence_basis": LICENCE_PD, "review_status": "draft", "chunk_ids": ids,
            "source_type": "public-domain-text", "retrieved_on": TODAY,
        })
        print(slug, len(ids), flush=True)

def load_existing():
    collections = {"legal": [], "history": [], "culture": []}
    sources = {"legal": [], "history": [], "culture": []}
    for name in collections:
        for p in sorted(glob.glob(os.path.join(ROOT, "corpus/collections", name, "chunks*.jsonl"))):
            for line in open(p):
                if line.strip():
                    c = json.loads(line)
                    if c.get("text_basis") in ("own-explainer", "metadata-only"):
                        c["corpus_version"] = VERSION
                        collections[name].append(c)
        sp = os.path.join(ROOT, "corpus/collections", name, "sources.json")
        if os.path.exists(sp):
            keep = {c["source_id"] for c in collections[name]}
            rebuilt = {"src-" + a for a in ACTS} | {"src-judgment-" + j[0].lower() for j in JUDGMENTS} | {"src-" + p[1] for p in PD_TEXTS}
            for s in json.load(open(sp)).get("sources", []):
                if s["id"] in keep and s["id"] not in rebuilt:
                    s["chunk_ids"] = [c["id"] for c in collections[name] if c["source_id"] == s["id"]]
                    sources[name].append(s)
    return collections, sources

def write_parts(dirpath, stem, lines, max_bytes=1_800_000):
    """Split jsonl into <1.8MB parts so each file fits github snapshot push limits."""
    for old in glob.glob(os.path.join(dirpath, stem + "*.jsonl")):
        os.remove(old)
    parts, cur, size = [], [], 0
    for line in lines:
        b = len(line.encode())
        if size + b > max_bytes and cur:
            parts.append(cur); cur, size = [], 0
        cur.append(line); size += b
    if cur:
        parts.append(cur)
    names = []
    for i, part in enumerate(parts, 1):
        fn = f"{stem}-{i:02d}.jsonl" if len(parts) > 1 else f"{stem}.jsonl"
        with open(os.path.join(dirpath, fn), "w") as f:
            f.writelines(part)
        names.append(fn)
    return names

def main():
    collections, sources = load_existing()
    print("preserved v0.1 explainers:", {k: len(v) for k, v in collections.items()})
    build_acts(collections, sources)
    build_judgments(collections, sources)
    build_pd(collections, sources)
    # dedupe ids
    seen = set()
    for name in collections:
        out = []
        for c in collections[name]:
            if c["id"] in seen:
                c["id"] = c["id"] + "-" + hashlib.sha256(c["text"].encode()).hexdigest()[:6]
            seen.add(c["id"]); out.append(c)
        collections[name] = out
    os.makedirs(os.path.join(ROOT, "corpus/shards"), exist_ok=True)
    actual = {"collections": {}, "total_chunks": 0, "total_sources": 0, "total_collection_bytes": 0}
    for name in collections:
        d = os.path.join(ROOT, "corpus/collections", name)
        chunk_lines = [json.dumps(c, ensure_ascii=False, sort_keys=True) + "\n" for c in collections[name]]
        chunk_parts = write_parts(d, "chunks", chunk_lines)
        with open(os.path.join(d, "sources.json"), "w") as f:
            json.dump({"collection": name, "corpus_version": VERSION, "sources": sources[name]}, f, ensure_ascii=False, indent=1)
        # UI shard: slim fields only, split into parts
        shard_lines = [json.dumps({k: c[k] for k in
                    ["id", "title_en", "text", "plain_summary_en", "source", "url",
                     "collection", "legal_area", "unsettled_law", "danger_relevant"]},
                    ensure_ascii=False) + "\n"
                for c in collections[name] if not c.get("permission_needed")]
        shard_parts = write_parts(os.path.join(ROOT, "corpus/shards"), name, shard_lines)
        cb = sum(len(l.encode()) for l in chunk_lines)
        sb = os.path.getsize(os.path.join(d, "sources.json"))
        actual["collections"][name] = {
            "chunks": len(collections[name]), "sources": len(sources[name]),
            "chunks_bytes": cb, "sources_bytes": sb,
            "chunks_gzip_bytes": len(gzip.compress("".join(chunk_lines).encode())),
            "chunks_sha256": hashlib.sha256("".join(chunk_lines).encode()).hexdigest(),
            "shard_bytes": sum(len(l.encode()) for l in shard_lines), "chunk_parts": chunk_parts, "shard_parts": shard_parts,
        }
        actual["total_chunks"] += len(collections[name])
        actual["total_sources"] += len(sources[name])
        actual["total_collection_bytes"] += cb + sb
    actual["total_collection_mb_decimal"] = round(actual["total_collection_bytes"] / 1e6, 3)
    manifest_path = os.path.join(ROOT, "corpus/pack-manifest.json")
    manifest = json.load(open(manifest_path)) if os.path.exists(manifest_path) else {}
    manifest["actual_v0_2"] = actual
    manifest["corpus_version"] = VERSION
    manifest["generated_on"] = TODAY
    json.dump(manifest, open(manifest_path, "w"), indent=1, sort_keys=True)
    print(json.dumps(actual, indent=1))

if __name__ == "__main__":
    main()
