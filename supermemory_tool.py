from strands_agents.tools.toolkit import Toolkit
import aiohttp
import asyncio

# class Toolkit:
#     def __init__(self):
#         pass

#     # Strands normally exposes this to register tools.
#     # But for your local testing, it can be a no-op.
#     def register(self, fn, name=None, description=None):
#         print(f"[DummyToolkit] Registered tool: {name}")
#         return fn

class SupermemoryTool(Toolkit):
    """
    A tool to interact with the Supermemory API for storing and searching text content.
    """

    BASE_URL = "https://api.supermemory.ai/"
    
    def __init__(self,API_KEY=None):
        super().__init__()
        self.API_KEY = API_KEY
        self.headers = {
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json"
                }
        self.register(self.supermemory_store, name="supermemory_store", description="Store text content into Supermemory.")
    async def supermemory_store(self, content: str):
        url = self.BASE_URL.rstrip("/") + "/v3/documents"
        payload = {"content": content}

        async with aiohttp.ClientSession(headers=self.headers) as session:
            async with session.post(url, json=payload) as res:
                return await res.json()
            

# if __name__ == "__main__":
#     # Example usage
#     async def main():
#         tool = SupermemoryTool(API_KEY="apikey_here")
#         store_response = await tool.supermemory_store(content="Add sample data here to test")
#         print("Store Response:", store_response)
#     asyncio.run(main())