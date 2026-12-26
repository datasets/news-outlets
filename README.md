Which news outlets exist in each country, and where are they online? This dataset lists about 8,800 newspapers, online newspapers, news websites and news agencies that have a website recorded on Wikidata, with each outlet's type, country, website, language, founding year and closing year where known, plus the number of outlets per country.

## What stands out

- **The United States dominates.** About 2,600 outlets, almost a third of the total, are American, far ahead of France, India and Russia (340 to 370 each).
- **Coverage is thin for most of the world.** About 140 of the 230 or so countries, territories and historical states listed have fewer than 10 outlets, which says more about Wikidata's coverage than about their press.
- **Some papers are centuries old.** The oldest recorded is Sweden's Post- och Inrikes Tidningar, founded in 1645 (it has been online only since January 2007 and still publishes; Wikidata, and so our file, wrongly has it closing in 2009). The London Gazette dates from 1665.
- **The best-known outlets**, by the number of Wikipedia editions and other Wikimedia sites that cover them, are The New York Times, CNN and The Guardian.

## Data

- `data/news-outlets.csv`: one row per outlet: Wikidata ID, name, type, country, country code, website, language, founded and dissolved years, and the number of Wikimedia sites (mostly Wikipedia editions) linked to it.
- `data/outlets-per-country.csv`: the number of outlets per country, and how many have no recorded closing date.

Where Wikidata records several values (types, countries, websites, languages), they are joined with " | ". An outlet with two countries counts once for each in the per-country table.

## Method and caveats

The list includes Wikidata items that are an instance of newspaper, daily newspaper, online newspaper, news website, news agency or news magazine and have both an official website and a country. Only those exact types are used, not narrower ones such as weekly, local or student newspapers or official gazettes, which would add about 1,500 outlets (and lift Brazil to second place). Broadcasters are included only where Wikidata also types them as a news website, as it does CNN, BBC News and Al Jazeera. Wikidata is edited by volunteers, so coverage is uneven: well-documented countries and languages are over-represented, and a missing outlet does not mean it does not exist. Countries are as Wikidata records them, which includes historical states (about 50 outlets, for example in the Russian Empire, the Soviet Union and British Raj) and Wales and Northern Ireland separately. Founding years are the earliest recorded and occasionally belong to a historical predecessor of the same name: the business daily Vedomosti, founded in 1999, shows 1703. Websites may be out of date or point to closed outlets; check `dissolved`.

## Source and licence

[Wikidata](https://www.wikidata.org/), queried on 19 December 2026 through [QLever](https://qlever.dev/wikidata), with the Wikidata Query Service as a fallback. Wikidata is dedicated to the public domain (CC0 1.0).

## Upkeep

Living, updated monthly. A GitHub Action (`.github/workflows/update.yml`) re-runs the query on the 5th of each month (`scripts/build.py`) and commits the CSVs when they change, after a data check.
