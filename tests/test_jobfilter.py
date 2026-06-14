import pytest
from jobfilter import score_job, filter_jobs


SAMPLE_JOBS = [
    {"title": "Python Developer", "description": "remote work", "salary": 90000, "company": "Acme"},
    {"title": "Java Engineer", "description": "on-site", "salary": 70000, "company": "Corp"},
    {"title": "Data Scientist", "description": "python and ml", "salary": 100000, "company": "DataCo"},
]


def test_score_keyword_in_title():
    job = {"title": "Python Developer", "description": "", "salary": 0}
    assert score_job(job, ["python"], 0) == 10


def test_score_keyword_in_description():
    job = {"title": "Engineer", "description": "uses python daily", "salary": 0}
    assert score_job(job, ["python"], 0) == 10


def test_score_salary_bonus():
    job = {"title": "Dev", "description": "", "salary": 80000}
    assert score_job(job, [], 80000) == 20


def test_score_combined():
    job = {"title": "Python Dev", "description": "", "salary": 90000}
    assert score_job(job, ["python"], 80000) == 30


def test_filter_returns_only_matches():
    results = filter_jobs(SAMPLE_JOBS, ["python"], 0)
    companies = [r["company"] for r in results]
    assert "Acme" in companies
    assert "DataCo" in companies
    assert "Corp" not in companies


def test_filter_sorted_by_score():
    results = filter_jobs(SAMPLE_JOBS, ["python"], 80000)
    scores = [r["score"] for r in results]
    assert scores == sorted(scores, reverse=True)


def test_filter_no_matches():
    results = filter_jobs(SAMPLE_JOBS, ["golang"], 200000)
    assert results == []
