from tools.base_tool import BaseTool
import aiohttp
import json

class GoogleSearchAgent(BaseTool):
    def __init__(self):
        super().__init__()

    async def execute(self, **kwargs):
        query = kwargs.get('query')
        if not query:
            return None

        async with aiohttp.ClientSession() as session:
            params = {'q': query}
            async with session.get('https://www.google.com/search', params=params) as response:
                html = await response.text()
                links = []
                for line in html.split('\n'):
                    if 'href' in line:
                        link = line.split('href="')[1].split('"')[0]
                        if link.startswith('/url?q='):
                            link = link.split('/url?q=')[1].split('&sa=')[0]
                            links.append(link)
                            if len(links) == 3:
                                break
                curl_commands = [f'curl {link}' for link in links]
                return curl_commands