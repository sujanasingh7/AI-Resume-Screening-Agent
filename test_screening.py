
from screening import screen_resumes

def test_screening_returns_ranked_results():
    job_description = """
    Python developer with SQL, Pandas,
    NumPy and Machine Learning skills.
    """

    resumes = [
        {
            "filename": "Rahul.txt",
            "text": "Python SQL Pandas NumPy Machine Learning"
        },
        {
            "filename": "Arjun.txt",
            "text": "Java HTML CSS JavaScript"
        },
        {
            "filename": "Priya.txt",
            "text": "Python SQL Pandas"
        }
    ]

    results = screen_resumes(job_description, resumes)

    assert len(results) == 3
    assert results[0]["overall_score"] >= results[1]["overall_score"]
    assert results[1]["overall_score"] >= results[2]["overall_score"]

    for result in results:
        assert "matched_skills" in result
        assert "missing_skills" in result
        assert "reasoning" in result
        assert 0 <= result["overall_score"] <= 100

    print("All screening tests passed!")

if __name__ == "__main__":
    test_screening_returns_ranked_results()
