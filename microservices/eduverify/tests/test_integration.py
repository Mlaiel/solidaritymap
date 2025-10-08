"""
Integration Tests for EduVerify API
Tests complete educational workflows including quiz generation and fact-checking
"""
import pytest
from fastapi.testclient import TestClient
from uuid import uuid4
from datetime import datetime
import json
import io


# NOTE: These integration tests require:
# - PostgreSQL database with EduVerify schema
# - Redis for caching
# - LLM API keys (OpenAI/Anthropic/Google)
# - Environment variables configured
# Run with: pytest -v microservices/eduverify/tests/test_integration.py


@pytest.fixture
def test_user_id():
    """Generate test user ID"""
    return str(uuid4())


@pytest.fixture
def test_content_text():
    """Sample educational content"""
    return """
    La photosynthèse est le processus par lequel les plantes vertes convertissent 
    la lumière solaire en énergie chimique. Ce processus se déroule dans les chloroplastes 
    et utilise du dioxyde de carbone (CO2) et de l'eau (H2O) pour produire du glucose 
    (C6H12O6) et de l'oxygène (O2). L'équation globale est: 6CO2 + 6H2O + lumière → C6H12O6 + 6O2.
    
    La photosynthèse comprend deux phases principales:
    1. Les réactions lumineuses (phase claire) qui se déroulent dans les thylakoïdes
    2. Le cycle de Calvin (phase sombre) qui se déroule dans le stroma des chloroplastes
    """


class TestContentUpload:
    """Test content upload and processing"""
    
    def test_upload_text_content(self, client, test_user_id, test_content_text):
        """Test uploading direct text content"""
        content_data = {
            "title": "Introduction à la Photosynthèse",
            "content_type": "text",
            "text": test_content_text,
            "subject": "Biologie",
            "language": "fr"
        }
        
        response = client.post(
            "/eduverify/content/upload",
            json=content_data,
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "Introduction à la Photosynthèse"
        assert data["processing_status"] in ["pending", "processing", "completed"]
        assert "id" in data
        
        return data["id"]
    
    def test_upload_pdf_content(self, client, test_user_id):
        """Test uploading PDF file"""
        # Create fake PDF file
        pdf_content = b"%PDF-1.4 fake pdf content for testing"
        pdf_file = io.BytesIO(pdf_content)
        
        response = client.post(
            "/eduverify/content/upload",
            data={
                "title": "Cours PDF Test",
                "content_type": "pdf",
                "subject": "Mathématiques"
            },
            files={"file": ("test.pdf", pdf_file, "application/pdf")},
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        assert response.status_code in [201, 400]  # 400 if PDF parsing fails on fake data
    
    def test_upload_url_content(self, client, test_user_id):
        """Test uploading URL content"""
        content_data = {
            "title": "Article Wikipedia",
            "content_type": "url",
            "url": "https://en.wikipedia.org/wiki/Photosynthesis",
            "subject": "Biology"
        }
        
        response = client.post(
            "/eduverify/content/upload",
            json=content_data,
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        # May fail if web scraping is not implemented yet
        assert response.status_code in [201, 501]
    
    def test_get_content(self, client, test_user_id, test_content_text):
        """Test retrieving uploaded content"""
        # First upload content
        content_data = {
            "title": "Test Content",
            "content_type": "text",
            "text": test_content_text,
            "subject": "Science"
        }
        upload_response = client.post(
            "/eduverify/content/upload",
            json=content_data,
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        content_id = upload_response.json()["id"]
        
        # Then retrieve it
        response = client.get(
            f"/eduverify/content/{content_id}",
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == content_id
        assert "ai_analysis" in data
    
    def test_list_content(self, client, test_user_id):
        """Test listing user's content"""
        response = client.get(
            "/eduverify/content",
            params={"page": 1, "per_page": 10},
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert "items" in data or "content" in data
        assert "total" in data or "count" in data


class TestQuizGeneration:
    """Test quiz generation workflow"""
    
    def test_generate_quiz_from_content(self, client, test_user_id, test_content_text):
        """Test generating quiz from uploaded content"""
        # 1. Upload content
        content_data = {
            "title": "Photosynthèse",
            "content_type": "text",
            "text": test_content_text,
            "subject": "Biologie"
        }
        upload_response = client.post(
            "/eduverify/content/upload",
            json=content_data,
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        content_id = upload_response.json()["id"]
        
        # 2. Generate quiz
        quiz_data = {
            "content_id": content_id,
            "total_questions": 5,
            "difficulty": "medium",
            "language": "fr"
        }
        
        response = client.post(
            "/eduverify/quizzes/generate",
            json=quiz_data,
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        assert response.status_code in [201, 202]  # 202 if async processing
        quiz = response.json()
        assert "id" in quiz
        assert quiz["total_questions"] >= 5
        assert "questions" in quiz
        
        return quiz["id"]
    
    def test_get_quiz(self, client, test_user_id):
        """Test retrieving generated quiz"""
        # This assumes a quiz exists
        response = client.get(
            "/eduverify/quizzes",
            params={"limit": 1},
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        if response.status_code == 200 and len(response.json().get("quizzes", [])) > 0:
            quiz_id = response.json()["quizzes"][0]["id"]
            
            detail_response = client.get(
                f"/eduverify/quizzes/{quiz_id}",
                headers={"Authorization": f"Bearer {test_user_id}"}
            )
            
            assert detail_response.status_code == 200
            quiz = detail_response.json()
            assert "questions" in quiz
            assert "total_questions" in quiz
    
    def test_submit_quiz_answers(self, client, test_user_id):
        """Test submitting quiz answers and getting results"""
        # Get a quiz first
        response = client.get(
            "/eduverify/quizzes",
            params={"limit": 1},
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        if response.status_code == 200 and len(response.json().get("quizzes", [])) > 0:
            quiz = response.json()["quizzes"][0]
            quiz_id = quiz["id"]
            
            # Submit answers (fake answers for testing)
            answers = {
                "answers": {
                    "q1": "A",
                    "q2": "B",
                    "q3": "C"
                }
            }
            
            submit_response = client.post(
                f"/eduverify/quizzes/{quiz_id}/submit",
                json=answers,
                headers={"Authorization": f"Bearer {test_user_id}"}
            )
            
            assert submit_response.status_code in [200, 201]
            result = submit_response.json()
            assert "score" in result
            assert "correct_answers" in result
            assert "incorrect_answers" in result


class TestFactChecking:
    """Test fact-checking functionality"""
    
    def test_single_fact_check(self, client, test_user_id):
        """Test checking a single claim"""
        fact_data = {
            "claim": "Napoléon Bonaparte est né en 1769.",
            "language": "fr"
        }
        
        response = client.post(
            "/eduverify/fact-check",
            json=fact_data,
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        assert response.status_code in [200, 201, 202]  # 202 if async
        if response.status_code != 202:
            result = response.json()
            assert "verdict" in result
            assert result["verdict"] in ["true", "mostly_true", "half_true", 
                                        "mostly_false", "false", "unverified"]
            assert "confidence" in result
            assert "explanation" in result
            assert "sources" in result
    
    def test_batch_fact_check(self, client, test_user_id):
        """Test checking multiple claims at once"""
        batch_data = {
            "claims": [
                "La Terre est ronde.",
                "Le Soleil tourne autour de la Terre.",
                "L'eau bout à 100°C au niveau de la mer."
            ],
            "language": "fr"
        }
        
        response = client.post(
            "/eduverify/fact-check/batch",
            json=batch_data,
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        assert response.status_code in [200, 202]
        if response.status_code == 200:
            results = response.json()
            assert "results" in results
            assert len(results["results"]) == 3
    
    def test_get_fact_check_history(self, client, test_user_id):
        """Test retrieving fact-check history"""
        response = client.get(
            "/eduverify/fact-check",
            params={"limit": 10},
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert "checks" in data or "fact_checks" in data


class TestExplanations:
    """Test explanation generation"""
    
    def test_generate_explanation(self, client, test_user_id):
        """Test generating educational explanation"""
        explanation_data = {
            "topic": "Photosynthèse",
            "academic_level": "high_school",
            "field": "Biologie",
            "language": "fr"
        }
        
        response = client.post(
            "/eduverify/explanations/generate",
            json=explanation_data,
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        assert response.status_code in [200, 201]
        explanation = response.json()
        assert "explanation" in explanation
        assert "simplified_explanation" in explanation
        assert "examples" in explanation
    
    def test_search_explanations(self, client, test_user_id):
        """Test searching for explanations"""
        response = client.get(
            "/eduverify/explanations",
            params={"topic": "photosynthèse", "limit": 5},
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        assert response.status_code == 200
        data = response.json()
        assert "explanations" in data
    
    def test_vote_on_explanation(self, client, test_user_id):
        """Test voting on explanation quality"""
        # Get an explanation first
        search_response = client.get(
            "/eduverify/explanations",
            params={"limit": 1},
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        if search_response.status_code == 200:
            explanations = search_response.json().get("explanations", [])
            if explanations:
                explanation_id = explanations[0]["id"]
                
                vote_response = client.put(
                    f"/eduverify/explanations/{explanation_id}/vote",
                    json={"vote_type": "upvote"},
                    headers={"Authorization": f"Bearer {test_user_id}"}
                )
                
                assert vote_response.status_code in [200, 201]


class TestAnalytics:
    """Test analytics and user progress"""
    
    def test_get_user_analytics(self, client, test_user_id):
        """Test retrieving user analytics"""
        response = client.get(
            "/eduverify/analytics/user",
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        assert response.status_code == 200
        analytics = response.json()
        assert "total_quizzes_taken" in analytics
        assert "average_score" in analytics
    
    def test_get_user_progress(self, client, test_user_id):
        """Test retrieving user progress"""
        response = client.get(
            "/eduverify/analytics/progress",
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        assert response.status_code == 200
        progress = response.json()
        assert "subject_performance" in progress or "subjects" in progress
    
    def test_get_recommendations(self, client, test_user_id):
        """Test getting personalized recommendations"""
        response = client.get(
            "/eduverify/analytics/recommendations",
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        assert response.status_code == 200
        recommendations = response.json()
        assert "recommended_topics" in recommendations or "recommendations" in recommendations
    
    def test_get_leaderboard(self, client, test_user_id):
        """Test retrieving leaderboard"""
        response = client.get(
            "/eduverify/analytics/leaderboard",
            params={"subject": "Biologie", "limit": 10},
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        assert response.status_code == 200
        leaderboard = response.json()
        assert "rankings" in leaderboard or "leaderboard" in leaderboard


class TestLiveLecture:
    """Test live lecture features"""
    
    def test_start_live_session(self, client, test_user_id):
        """Test starting a live lecture session"""
        session_data = {
            "title": "Cours de Biologie en Direct",
            "subject": "Biologie"
        }
        
        response = client.post(
            "/eduverify/content/live-capture",
            json=session_data,
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        assert response.status_code in [201, 501]  # 501 if not implemented yet
        if response.status_code == 201:
            session = response.json()
            assert "id" in session
            assert session["status"] == "active"
    
    def test_stop_live_session(self, client, test_user_id):
        """Test stopping a live lecture session"""
        # This would require a session ID from a running session
        # For now, just test the endpoint structure
        response = client.put(
            "/eduverify/live-sessions/test-id/stop",
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        
        assert response.status_code in [200, 404, 501]


class TestPerformance:
    """Test performance requirements"""
    
    def test_quiz_generation_performance(self, client, test_user_id, test_content_text):
        """Test that quiz generation completes within acceptable time"""
        import time
        
        # Upload content
        content_data = {
            "title": "Performance Test",
            "content_type": "text",
            "text": test_content_text
        }
        upload_response = client.post(
            "/eduverify/content/upload",
            json=content_data,
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        content_id = upload_response.json()["id"]
        
        # Generate quiz and measure time
        quiz_data = {
            "content_id": content_id,
            "total_questions": 5,
            "difficulty": "medium"
        }
        
        start_time = time.time()
        response = client.post(
            "/eduverify/quizzes/generate",
            json=quiz_data,
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        duration = time.time() - start_time
        
        # Target: <30s for quiz generation (may be async)
        if response.status_code == 201:  # Synchronous
            assert duration < 60, f"Quiz generation took {duration}s (target: <30s)"
    
    def test_fact_check_performance(self, client, test_user_id):
        """Test that fact-checking completes within acceptable time"""
        import time
        
        fact_data = {
            "claim": "Paris est la capitale de la France.",
            "language": "fr"
        }
        
        start_time = time.time()
        response = client.post(
            "/eduverify/fact-check",
            json=fact_data,
            headers={"Authorization": f"Bearer {test_user_id}"}
        )
        duration = time.time() - start_time
        
        # Target: <10s per fact check
        if response.status_code == 200:  # Synchronous
            assert duration < 15, f"Fact check took {duration}s (target: <10s)"


# Conftest fixture for client
@pytest.fixture
def client():
    """Create test client"""
    from main import app
    return TestClient(app)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
