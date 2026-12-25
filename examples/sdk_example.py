"""Monster scraper API: DataGuru Python SDK example.

Runs DataGuru's Monster APIs and prints the JSON they return:
  - Monster Job Search: $0.0018 per successful request ($1.80 per 1,000)
  - Monster Job Details: $0.0018 per successful request ($1.80 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py monster-job-search
"""
import json
import re
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError


def first_url(data, pattern):
    """The first URL in an API response that matches pattern."""
    match = re.search(pattern, json.dumps(data))
    if not match:
        raise DataGuruError("No matching URL in the search results; try another search.")
    return match.group(0)


def monster_job_search(dg):
    """Monster Job Search: Search Monster.com job listings by keyword and location and get matching jobs with titles, companies, locations, salaries, employment types, posting dates, summaries and apply links."""
    return dg.call(
        "monster-job-search",
        query="product manager",
    )


def monster_job_details(dg):
    """Monster Job Details. Finds a URL with Monster Job Search first (both calls are billed)."""
    results = monster_job_search(dg)
    url = first_url(results, r"https://www\.monster\.com/job-openings/[\w%./?=&~-]+")
    return dg.call("monster-job-details", job_url=url)


EXAMPLES = {
    "monster-job-search": monster_job_search,
    "monster-job-details": monster_job_details,
}
DEFAULT = ['monster-job-search', 'monster-job-details']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
