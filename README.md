Which news outlets exist in each country, and where are they online? This dataset lists about 8,800 newspapers, online newspapers, news websites and news agencies that have a website recorded on Wikidata, with each outlet's type, country, website, language, founding year and closing year where known, plus the number of outlets per country.

## What stands out

- **The United States dominates.** About 2,600 outlets, almost a third of the total, are American, far ahead of France, India and Russia (about 350 each).
- **Coverage is thin for most of the world.** About 140 of the 233 countries and territories have fewer than 10 outlets listed, which says more about Wikidata's coverage than about their press.
- **Some papers are centuries old.** The oldest recorded is Sweden's Post- och Inrikes Tidningar, founded in 1645, followed by The London Gazette (1665).
- **The best-known outlets** by number of Wikipedia articles are The New York Times, CNN and The Guardian.

## Data

- `data/news-outlets.csv`: one row per outlet: Wikidata ID, name, type, country, country code, website, language, founded and dissolved years, and the number of Wikipedia language editions with an article about it.
- `data/outlets-per-country.csv`: the number of outlets per country, and how many have no recorded closing date.

Where Wikidata records several values (types, countries, websites, languages), they are joined with " | ". An outlet with two countries counts once for each in the per-country table.

## Method and caveats

The list includes Wikidata items that are an instance of newspaper, daily newspaper, online newspaper, news website, news agency or news magazine and have both an official website and a country. Broadcasters and television stations are left out. Wikidata is edited by volunteers, so coverage is uneven: well-documented countries and languages are over-represented, and a missing outlet does not mean it does not exist. Countries are as Wikidata records them, which includes a few historical states (such as British Raj). Founding years are as recorded and occasionally belong to a historical predecessor of the same name. Websites may be out of date or point to closed outlets; check `dissolved`.

## Source and licence

[Wikidata](https://www.wikidata.org/), queried on 19 December 2026 through [QLever](https://qlever.dev/wikidata), with the Wikidata Query Service as a fallback. Wikidata is dedicated to the public domain (CC0 1.0).

## Upkeep

Living, updated monthly. A GitHub Action (`.github/workflows/update.yml`) re-runs the query on the 5th of each month (`scripts/build.py`) and commits the CSVs when they change, after a data check.
