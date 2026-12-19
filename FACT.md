# Fact check

Reviewer: fresh Claude Opus subagent (Codex out of quota), 19 December 2026, independent of the wrangler, given the package and live QLever access.

Checked: 40 random rows against Wikidata (all match); aggregation, joins, earliest founding year, country filter, name fallback; every README number; type coverage (exact types vs subclasses); script failure modes.

Verdict: PASS WITH FIXES. Fixed: country values pointing at items with no English name dropped (one disambiguation page); README says broadcasters typed as news websites are included and subclasses (weekly, local, student papers, gazettes) are not; prominence column renamed wikimedia_sitelinks; France/India/Russia 340-370; The London Gazette is the oldest still running; Vedomosti founding-year example; sanity check counts distinct outlets; job timeout added.
