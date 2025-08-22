import os
import requests
import pytest
from typing import List, Dict, Any, Tuple

# --- Configuration ---
BASE_URL = os.environ.get("TUBE_SORTER_API_URL", "https://tube-sorter.preview.emergentagent.com")
API_URL = f"{BASE_URL}/api"
HEADERS = {'Content-Type': 'application/json'}

# --- Test Cases ---

def test_health_check() -> None:
    """Tests the basic health endpoint to ensure the API is responsive."""
    print("\n🔍 Testing Health Check...")
    url = f"{API_URL}/health"
    print(f"   URL: {url}")

    response = requests.get(url, headers=HEADERS, timeout=10)

    print(f"   Response Status: {response.status_code}")
    assert response.status_code == 200, f"Expected status 200, got {response.status_code}"

    response_data = response.json()
    print(f"   Response: {response_data}")
    assert response_data.get("status") == "ok", "Health check did not return 'ok'"
    print("✅ Passed - Health Check")

def test_deduplicate_endpoint() -> None:
    """
    Tests the deduplicate endpoint with a list of sample YouTube URLs.
    Verifies the counts, duplicate information, and the structure of the response.
    """
    print("\n🔍 Testing Deduplicate URLs...")
    url = f"{API_URL}/utils/deduplicate"
    print(f"   URL: {url}")

    test_urls: List[str] = [
        "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        "https://youtu.be/dQw4w9WgXcQ",
        "https://www.youtube.com/watch?v=aqz-KE-bpKQ"
    ]

    response = requests.post(url, json={"urls": test_urls}, headers=HEADERS, timeout=10)

    print(f"   Response Status: {response.status_code}")
    assert response.status_code == 200, f"Expected status 200, got {response.status_code}"

    response_data = response.json()
    print(f"   Response: {response_data}")

    # Verify response structure and values
    assert response_data.get("total_count") == 3, "Total count should be 3"
    assert response_data.get("unique_count") == 2, "Unique count should be 2"
    assert len(response_data.get("cleaned_urls", [])) == 2, "Should have 2 cleaned URLs"

    # Check for the specific duplicate
    duplicates = response_data.get("duplicates", [])
    assert len(duplicates) == 1, "Should be one duplicate entry"
    duplicate_entry = duplicates[0]
    assert duplicate_entry.get("key") == "dQw4w9WgXcQ", "Duplicate key mismatch"
    assert duplicate_entry.get("count") == 2, "Duplicate count should be 2"
    print("✅ All deduplicate validations passed")

def test_parse_playlist_endpoint() -> None:
    """Tests the parse playlist endpoint with a valid YouTube playlist URL."""
    print("\n🔍 Testing Parse Playlist URL...")
    url = f"{API_URL}/utils/parse-playlist"
    print(f"   URL: {url}")

    test_playlist_url = "https://www.youtube.com/playlist?list=PL9tY0BWXOZFtY8kzj-EXAMPLE"

    response = requests.post(url, json={"url": test_playlist_url}, headers=HEADERS, timeout=10)

    print(f"   Response Status: {response.status_code}")
    assert response.status_code == 200, f"Expected status 200, got {response.status_code}"

    response_data = response.json()
    print(f"   Response: {response_data}")

    expected_id = "PL9tY0BWXOZFtY8kzj-EXAMPLE"
    assert response_data.get("playlist_id") == expected_id, f"Expected playlist_id '{expected_id}'"
    print("✅ Playlist parsing validation passed")

def test_invalid_playlist_url_returns_400() -> None:
    """Tests that the parse playlist endpoint returns a 400 Bad Request for an invalid URL."""
    print("\n🔍 Testing Parse Invalid Playlist URL...")
    url = f"{API_URL}/utils/parse-playlist"
    print(f"   URL: {url}")

    invalid_url = "https://www.youtube.com/watch?v=invalid"

    response = requests.post(url, json={"url": invalid_url}, headers=HEADERS, timeout=10)

    print(f"   Response Status: {response.status_code}")
    assert response.status_code == 400, f"Expected status 400 for invalid URL, got {response.status_code}"

    response_data = response.json()
    print(f"   Response: {response_data}")
    assert "detail" in response_data, "Error response should contain a 'detail' key"
    assert "No playlist ID found" in response_data["detail"], "Error message mismatch"
    print("✅ Passed - Invalid playlist URL correctly handled")
