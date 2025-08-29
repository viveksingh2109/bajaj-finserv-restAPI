import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


class TestHealthEndpoints:
    def test_root_endpoint(self):
        """Test root health check endpoint"""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "version" in data
        assert "endpoints" in data
    
    def test_get_bfhl(self):
        """Test GET /bfhl endpoint"""
        response = client.get("/bfhl")
        assert response.status_code == 200
        data = response.json()
        assert data == {"operation_code": 1}


class TestPostBFHL:
    def test_example_a(self):
        """Test Example A: ["a","1","334","4","R","$"]"""
        payload = {"data": ["a","1","334","4","R","$"]}
        response = client.post("/bfhl", json=payload)
        
        assert response.status_code == 200
        data = response.json()
        
        # Verify structure
        assert data["is_success"] == True
        assert "user_id" in data
        assert "email" in data
        assert "roll_number" in data
        
        # Verify classification results
        assert data["odd_numbers"] == ["1"]
        assert data["even_numbers"] == ["334", "4"]
        assert data["alphabets"] == ["A", "R"]
        assert data["special_characters"] == ["$"]
        assert data["sum"] == "339"
        assert data["concat_string"] == "Ra"
    
    def test_example_b_numbers_only(self):
        """Test Example B: ["2","4","5","92"]"""
        payload = {"data": ["2","4","5","92"]}
        response = client.post("/bfhl", json=payload)
        
        assert response.status_code == 200
        data = response.json()
        
        assert data["is_success"] == True
        assert data["odd_numbers"] == ["5"]
        assert data["even_numbers"] == ["2", "4", "92"]
        assert data["alphabets"] == []
        assert data["special_characters"] == []
        assert data["sum"] == "103"
        assert data["concat_string"] == ""
    
    def test_example_c_alphabets_only(self):
        """Test Example C: ["A","C","Z","c","i"]"""
        payload = {"data": ["A","C","Z","c","i"]}
        response = client.post("/bfhl", json=payload)
        
        assert response.status_code == 200
        data = response.json()
        
        assert data["is_success"] == True
        assert data["odd_numbers"] == []
        assert data["even_numbers"] == []
        assert data["alphabets"] == ["A", "C", "Z", "C", "I"]
        assert data["special_characters"] == []
        assert data["sum"] == "0"
        assert data["concat_string"] == "IcZcA"
    
    def test_empty_data(self):
        """Test with empty data array"""
        payload = {"data": []}
        response = client.post("/bfhl", json=payload)
        
        assert response.status_code == 200
        data = response.json()
        
        assert data["is_success"] == True
        assert data["odd_numbers"] == []
        assert data["even_numbers"] == []
        assert data["alphabets"] == []
        assert data["special_characters"] == []
        assert data["sum"] == "0"
        assert data["concat_string"] == ""


class TestErrorHandling:
    def test_missing_data_field(self):
        """Test with missing data field"""
        payload = {"wrong_field": ["1", "2"]}
        response = client.post("/bfhl", json=payload)
        
        assert response.status_code == 422  # Validation error


if __name__ == "__main__":
    pytest.main([__file__])
