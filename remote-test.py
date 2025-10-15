import asyncio
from fastmcp import Client

client = Client("http://math:3000/sse")

async def main():
    async with client:
        # Basic server interaction
        await client.ping()
        
        # List available operations
        tools = await client.list_tools()
        #resources = await client.list_resources()
        #prompts = await client.list_prompts()
        
        # Execute operations
        result = await client.call_tool("calc", {"a": "1", "b": "2", "op": "add"})
        print(result)

        #print(tools)

asyncio.run(main())