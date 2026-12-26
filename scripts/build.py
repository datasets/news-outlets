"""Build data/news-outlets.csv and data/outlets-per-country.csv from Wikidata (CC0).

Queries QLever's copy of Wikidata, falling back to the Wikidata Query Service, for items that are an instance of
a news-outlet type (newspaper, daily newspaper, online newspaper, news website, news agency, news magazine)
and have an official website (P856) and a country (P17). One row per item; several values are joined with " | ".
"""
import csv, io, os, sys, time
from collections import Counter, defaultdict
import urllib.parse, urllib.request

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
ENDPOINTS = ["https://qlever.dev/api/wikidata", "https://query.wikidata.org/sparql"]
TYPES = {"Q11032": "newspaper", "Q1110794": "daily newspaper", "Q1153191": "online newspaper", "Q17232649": "news website",
         "Q192283": "news agency", "Q1684600": "news magazine"}
QUERY = """PREFIX wd: <http://www.wikidata.org/entity/> PREFIX wdt: <http://www.wikidata.org/prop/direct/>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#> PREFIX schema: <http://schema.org/> PREFIX wikibase: <http://wikiba.se/ontology#>
SELECT ?o ?t ?web ?c ?ciso ?cl ?ol_en ?ol_any ?lang ?inc ?dis ?links WHERE {
  VALUES ?t { %s }
  ?o wdt:P31 ?t ; wdt:P856 ?web ; wdt:P17 ?c .
  OPTIONAL { ?c wdt:P297 ?ciso }
  OPTIONAL { ?c rdfs:label ?cl FILTER(lang(?cl) = "en") }
  OPTIONAL { ?o rdfs:label ?ol_en FILTER(lang(?ol_en) = "en") }
  OPTIONAL { ?o rdfs:label ?ol_any }
  OPTIONAL { ?o wdt:P407 ?l . ?l rdfs:label ?lang FILTER(lang(?lang) = "en") }
  OPTIONAL { ?o wdt:P571 ?inc }
  OPTIONAL { ?o wdt:P576 ?dis }
  OPTIONAL { ?o wikibase:sitelinks ?links }
}""" % " ".join(f"wd:{q}" for q in TYPES)


def fetch():
    for endpoint in ENDPOINTS:
        for attempt in range(3):
            try:
                req = urllib.request.Request(endpoint, data=urllib.parse.urlencode({"query": QUERY}).encode(),
                                             headers={"User-Agent": UA, "Accept": "text/csv"})
                text = urllib.request.urlopen(req, timeout=600).read().decode("utf-8")
                rows = list(csv.DictReader(io.StringIO(text)))
                outlets = len({r["o"] for r in rows})
                if outlets > 7000:
                    return rows
                print(endpoint, "returned only", outlets, "outlets", file=sys.stderr)
            except Exception as e:  # network errors, timeouts, bad responses
                print(endpoint, "failed:", e, file=sys.stderr)
            time.sleep(20 * (attempt + 1))
    sys.exit("no endpoint answered")


qid = lambda uri: uri.rsplit("/", 1)[1]
items = defaultdict(lambda: defaultdict(set))
for r in fetch():
    if not r["c"].startswith("http://www.wikidata.org/entity/") or not r["cl"]:
        continue  # country recorded as "unknown value", or pointing at an item with no English name (e.g. a disambiguation page)
    o = items[qid(r["o"])]
    o["type"].add(TYPES[qid(r["t"])])
    o["website"].add(r["web"])
    o["country"].add(r["cl"])
    if r["ciso"]:
        o["iso"].add(r["ciso"])
    elif r["cl"] == "Netherlands":  # Wikidata gives the code NL to the Kingdom of the Netherlands only
        o["iso"].add("NL")
    if r["ol_en"]:
        o["name_en"].add(r["ol_en"])
    if r["ol_any"]:
        o["name_any"].add(r["ol_any"])
    if r["lang"]:
        o["language"].add(r["lang"])
    if r["inc"][:4].isdigit():  # skip blanks and BCE dates
        o["inception"].add(r["inc"][:4])
    if r["dis"][:4].isdigit():
        o["dissolved"].add(r["dis"][:4])
    if r["links"]:
        o["links"].add(int(r["links"]))

j = lambda s: " | ".join(sorted(s))
out = []
for q, o in items.items():
    name = min(o["name_en"]) if o["name_en"] else (min(o["name_any"]) if o["name_any"] else q)
    out.append({"wikidata": q, "name": name, "type": j(o["type"]), "country": j(o["country"]), "country_code": j(o["iso"]),
                "website": j(o["website"]), "language": j(o["language"]), "founded": min(o["inception"], key=int) if o["inception"] else "",
                "dissolved": min(o["dissolved"]) if o["dissolved"] else "", "wikimedia_sitelinks": max(o["links"]) if o["links"] else 0})
out.sort(key=lambda x: (x["country"], -x["wikimedia_sitelinks"], x["name"]))
with open(os.path.join(ROOT, "data", "news-outlets.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(out)

per = Counter()
active = Counter()
for x in out:
    for c in x["country"].split(" | "):
        per[c] += 1
        active[c] += not x["dissolved"]
with open(os.path.join(ROOT, "data", "outlets-per-country.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["country", "outlets", "outlets_not_dissolved"])
    for c, n in sorted(per.items(), key=lambda kv: (-kv[1], kv[0])):
        w.writerow([c, n, active[c]])
print(len(out), "outlets in", len(per), "countries", file=sys.stderr)
