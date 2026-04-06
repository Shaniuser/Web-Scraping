import pytest
from httpx import AsyncClient


class TestPostEndpoints:
    @pytest.mark.anyio
    async def test_get_posts_empty(self, client: AsyncClient):
        """Test getting posts when database is empty"""
        response = await client.get("/api/v1/posts/")
        
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 0
        
    @pytest.mark.anyio
    async def test_create_post_unauthorized(self, client: AsyncClient):
        """Test creating a post without authentication fails"""
        response = await client.post(
            "/api/v1/posts/",
            json={
                "title": "Test Post",
                "content": "This is test content"
            }
        )
        
        # Should return 401 Unauthorized
        assert response.status_code == 401
        
    @pytest.mark.anyio
    async def test_get_post_not_found(self, client: AsyncClient):
        """Test getting a non-existent post"""
        response = await client.get("/api/v1/posts/999")
        
        assert response.status_code == 404
