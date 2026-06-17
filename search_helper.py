import aiohttp
import re
from typing import Optional

class SearchHelper:
    """Helper class to search for information and answers"""
    
    def __init__(self):
        self.base_url = "https://api.duckduckgo.com"
    
    async def search(self, query: str) -> Optional[str]:
        """
        Search for information using DuckDuckGo
        Returns the first relevant result or snippet
        """
        try:
            async with aiohttp.ClientSession() as session:
                params = {
                    "q": query,
                    "format": "json",
                    "no_redirect": 1
                }
                async with session.get(self.base_url, params=params) as response:
                    if response.status == 200:
                        data = await response.json()
                        
                        # Try to get answer first
                        if data.get("Answer"):
                            return data["Answer"]
                        
                        # Try abstract
                        if data.get("AbstractText"):
                            return data["AbstractText"]
                        
                        # Try related topics
                        if data.get("RelatedTopics"):
                            for topic in data["RelatedTopics"]:
                                if isinstance(topic, dict) and topic.get("Text"):
                                    return topic["Text"]
                        
                        return None
        except Exception as e:
            print(f"Search error: {e}")
            return None
    
    async def get_stack_overflow_results(self, query: str) -> Optional[str]:
        """
        Search Stack Overflow style results
        Using a simple web search approach
        """
        try:
            async with aiohttp.ClientSession() as session:
                search_query = f"site:stackoverflow.com {query}"
                params = {
                    "q": search_query,
                    "format": "json"
                }
                async with session.get(self.base_url, params=params) as response:
                    if response.status == 200:
                        data = await response.json()
                        if data.get("AbstractText"):
                            return data["AbstractText"]
        except Exception as e:
            print(f"Stack Overflow search error: {e}")
            return None
    
    @staticmethod
    def clean_response(text: str, max_length: int = 300) -> str:
        """
        Clean up search response for Discord
        Removes HTML tags and shortens if needed
        """
        # Remove HTML tags
        text = re.sub(r'<[^>]+>', '', text)
        # Remove extra whitespace
        text = ' '.join(text.split())
        # Shorten if too long
        if len(text) > max_length:
            text = text[:max_length].rsplit(' ', 1)[0] + "..."
        return text