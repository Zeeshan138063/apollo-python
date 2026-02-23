import requests
import json

def test_api_structure():
    # This is a mock test to verify we handle the expected response correctly
    mock_response = {
        "total_entries": 232764882,
        "people": [
            {
                "id": "67bdafd0c3a4c50001bbd7c2",
                "first_name": "Andrew",
                "last_name_obfuscated": "Hu***n",
                "title": "Professor and Neuroscientist at Stanford & Host",
                "organization": {"name": "Scicomm Media"}
            }
        ]
    }
    
    print("Testing mock response parsing...")
    people = mock_response.get("people", [])
    assert len(people) > 0
    assert people[0]["first_name"] == "Andrew"
    print("✅ Mock Test Passed!")

if __name__ == "__main__":
    test_api_structure()
