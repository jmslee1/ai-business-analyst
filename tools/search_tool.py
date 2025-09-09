from typing import Any, Dict
import requests

class SearchTool:
    def __init__(self, api_key: str):
        self.api_key = api_key

    def search(self, query: str) -> Dict[str, Any]:
        url = f"https://api.example.com/search?q={query}&api_key={self.api_key}"
        response = requests.get(url)

        if response.status_code == 200:
            return response.json()
        else:
            return {"error": "Search request failed", "status_code": response.status_code}

search_tool = SearchTool(api_key="YOUR_API_KEY")