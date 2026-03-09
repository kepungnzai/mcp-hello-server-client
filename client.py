import asyncio
from fastmcp import Client

async def main():
    # Connect to your server script directly
    # FastMCP starts the process and manages communication
    async with Client("main.py") as client:
        # 1. See what tools are available
        tools = await client.list_tools()
        print(f"Available tools: {[t.name for t in tools]}")

        # 2. Call a specific tool
        # Arguments are passed as a dictionary
        result = await client.call_tool("calculate_tax", {"amount": 100.0, "rate": 0.15})
        
        # Result content is usually a list of text/image blocks
        print(f"Result: {result.content[0].text}")

if __name__ == "__main__":
    asyncio.run(main())