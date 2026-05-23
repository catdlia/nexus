from tools.base_tool import BaseTool
import urllib.request
import json
import re

class SearchAgent(BaseTool):
    def __init__(self):
        super().__init__()

    async def execute(self, **kwargs):
        query = kwargs.get('query')
        if not query:
            return []
        
        url = f"https://www.google.com/search?q={query}"
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        response = urllib.request.urlopen(req)
        html = response.read().decode('utf-8')
        
        links = re.findall(r'<a href="([^"]+)"', html)
        links = [link for link in links if link.startswith('http')]
        links = links[:3]
        
        curl_commands = []
        for link in links:
            curl_command = f"curl -X GET '{link}'"
            curl_commands.append(curl_command)
        
        return curl_commands