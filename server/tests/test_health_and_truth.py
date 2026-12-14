from fastapi.testclient import TestClient

from app.main import app


def test_health_endpoint() -> None:
    with TestClient(app) as client:
        response = client.get("/api/v1/health")
        assert response.status_code == 200
        assert response.json()["status"] == "ok"


def test_truth_engine_rejects_ineligible_batch() -> None:
    with TestClient(app) as client:
        payload = {
            "candidate": {
                "graduation_year": 2023,
                "years_of_experience": 1.0,
                "degree": "B.Tech Computer Science",
                "cgpa": 8.1,
                "skills": ["Python", "FastAPI", "PostgreSQL"],
                "location": "Bengaluru",
            },
            "job": {
                "title": "New Grad SDE",
                "company_name": "Atlassian",
                "allowed_grad_years": [2025, 2026],
                "min_yoe": 0.0,
                "required_degrees": ["B.Tech", "B.E"],
                "min_cgpa": 7.0,
                "required_skills": ["Python", "PostgreSQL"],
                "preferred_skills": ["Docker"],
            },
        }
        response = client.post("/api/v1/truth/check", json=payload)
        assert response.status_code == 200
        data = response.json()
        assert data["hard_filters_passed"] is False
        assert "Ineligible" in data["verdict"]
        assert any("2025, 2026" in r for r in data["truthful_reasons"])


def test_truth_engine_approves_strong_match() -> None:
    with TestClient(app) as client:
        payload = {
            "candidate": {
                "graduation_year": 2025,
                "years_of_experience": 1.0,
                "degree": "B.Tech IT",
                "cgpa": 8.5,
                "skills": ["Python", "FastAPI", "PostgreSQL", "Docker"],
                "location": "Bengaluru",
            },
            "job": {
                "title": "Backend Engineer",
                "company_name": "Razorpay",
                "allowed_grad_years": [2024, 2025],
                "min_yoe": 0.0,
                "max_yoe": 2.0,
                "required_degrees": ["B.Tech", "B.E"],
                "min_cgpa": 7.0,
                "required_skills": ["Python", "FastAPI", "PostgreSQL"],
                "preferred_skills": ["Docker"],
            },
        }
        response = client.post("/api/v1/truth/check", json=payload)
        assert response.status_code == 200
        data = response.json()
        assert data["hard_filters_passed"] is True
        assert data["match_percentage"] == 100.0
        assert "Strong Match" in data["verdict"]
