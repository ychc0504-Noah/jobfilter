"""
jobfilter: filter and score job listings from a JSON file.
"""

import json
import argparse


def load_jobs(path: str) -> list[dict]:
    with open(path) as f:
        return json.load(f)


def score_job(job: dict, keywords: list[str], min_salary: int) -> int:
    score = 0
    title = job.get("title", "").lower()
    description = job.get("description", "").lower()
    salary = job.get("salary", 0)

    for kw in keywords:
        if kw.lower() in title or kw.lower() in description:
            score += 10

    if min_salary > 0 and salary and salary >= min_salary:
        score += 20

    return score


def filter_jobs(jobs: list[dict], keywords: list[str], min_salary: int) -> list[dict]:
    results = []
    for job in jobs:
        s = score_job(job, keywords, min_salary)
        if s > 0:
            results.append({**job, "score": s})
    return sorted(results, key=lambda j: j["score"], reverse=True)


def main():
    parser = argparse.ArgumentParser(description="Filter and score job listings.")
    parser.add_argument("--input", required=True, help="Path to jobs JSON file")
    parser.add_argument("--keywords", default="", help="Comma-separated keywords")
    parser.add_argument("--min-salary", type=int, default=0, help="Minimum salary")
    args = parser.parse_args()

    keywords = [k.strip() for k in args.keywords.split(",") if k.strip()]
    jobs = load_jobs(args.input)
    results = filter_jobs(jobs, keywords, args.min_salary)

    print(f"Found {len(results)} matching jobs:\n")
    for job in results:
        print(f"[{job['score']:>3}] {job.get('title', 'N/A')} — {job.get('company', 'N/A')}")


if __name__ == "__main__":
    main()
