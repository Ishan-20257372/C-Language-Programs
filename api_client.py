import requests
import json
from typing import Dict, Any, Optional

# The base URL for a simple, public API (Example: JSONPlaceholder for testing)
API_BASE_URL = "https://jsonplaceholder.typicode.com"

def fetch_data_from_api(endpoint: str, item_id: Optional[int] = None) -> Optional[Dict[str, Any]]:
    """
    Fetches data from a specific API endpoint.

    Args:
        endpoint: The API resource path (e.g., 'posts', 'users').
        item_id: Optional ID of a specific resource to fetch.

    Returns:
        A dictionary containing the parsed JSON data, or None on failure.
    """
    url = f"{API_BASE_URL}/{endpoint}"
    if item_id is not None:
        url = f"{url}/{item_id}"

    print(f"Attempting to fetch data from: {url}")

    try:
        # Perform the HTTP GET request
        response = requests.get(url, timeout=10) # Set a timeout for safety

        # Check if the request was successful (status code 200-299)
        response.raise_for_status() 

        # Return the parsed JSON data
        return response.json()

    except requests.exceptions.HTTPError as e:
        print(f"HTTP Error occurred: {e}. Status Code: {response.status_code}")
        return None
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to the API server.")
        return None
    except requests.exceptions.Timeout:
        print("Error: The request timed out.")
        return None
    except requests.exceptions.RequestException as e:
        print(f"An unexpected request error occurred: {e}")
        return None

# --- Example Usage ---

# 1. Fetch a single post (Item ID = 5)
post_id = 5
post_data = fetch_data_from_api('posts', post_id)

print("\n--- Fetched Single Post Data ---")
if post_data:
    # Use json.dumps for clean, readable output of the dictionary
    print(f"Title for Post {post_id}: {post_data.get('title')}")
    print("-" * 30)

# 2. Fetch all users
users_data = fetch_data_from_api('users')

print("\n--- Fetched First 3 Users ---")
if users_data and isinstance(users_data, list):
    for user in users_data[:3]:
        print(f"ID: {user['id']}, Name: {user['name']}, Email: {user['email']}")

# 3. Test a non-existent item (should result in a 404 HTTP Error)
print("\n--- Testing Failure (404) ---")
fetch_data_from_api('posts', 9999)
