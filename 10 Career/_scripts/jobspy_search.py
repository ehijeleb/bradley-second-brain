"""Indeed search for the openings search (added 31-12-2026).

Google Jobs through JobSpy returned nothing when tested on 31-12-2026, so this
uses Indeed only. Uses python-jobspy (python -m pip install python-jobspy). Prints one line per
listing: site | posted | title | company | location | url. Every hit still has
to be verified on the employer's own page before it's kept.

Usage:
    python "10 Career/_scripts/jobspy_search.py"            # default terms, last 72 hours
    python "10 Career/_scripts/jobspy_search.py" 24 "graduate data analyst"
"""
import sys, re, warnings, logging
warnings.filterwarnings("ignore")
logging.disable(logging.CRITICAL)
from jobspy import scrape_jobs

HOURS = int(sys.argv[1]) if len(sys.argv) > 1 else 72
TERMS = sys.argv[2:] or [
    "graduate data analyst", "junior data analyst", "graduate analyst",
    "junior BI analyst", "MI analyst graduate", "trading operations analyst",
    "trading assistant graduate", "junior insights analyst", "commercial analyst graduate",
    "sports data analyst", "junior data scientist", "risk analyst graduate",
]
SKIP = re.compile(r"\b(senior|lead|principal|head of|manager|director|sr\.?|staff|architect|engineer)\b", re.I)

seen, rows = set(), []
for term in TERMS:
    for site, kwargs in (("indeed", {"country_indeed": "UK"}),):
        try:
            df = scrape_jobs(site_name=[site], search_term=term, location="London, UK",
                             results_wanted=25, hours_old=HOURS, verbose=0, **kwargs)
        except Exception as e:
            print(f"! {site} '{term}': {type(e).__name__}", file=sys.stderr)
            continue
        for _, r in df.iterrows():
            title, company = str(r.get("title", "")), str(r.get("company", ""))
            key = (title.lower(), company.lower())
            if key in seen or SKIP.search(title):
                continue
            seen.add(key)
            rows.append((site, str(r.get("date_posted", ""))[:10], title, company,
                         str(r.get("location", "")), str(r.get("job_url", ""))))

rows.sort(key=lambda x: x[1], reverse=True)
for row in rows:
    print(" | ".join(row))
print(f"\n{len(rows)} listings ({HOURS}h, {len(TERMS)} terms)", file=sys.stderr)
