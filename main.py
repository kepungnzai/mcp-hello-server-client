from mcp.server.fastmcp import FastMCP

# 1. Initialize the MCP Server
mcp = FastMCP("MyHelperServer")

# 2. Define a Tool
@mcp.tool()
def calculate_tax(amount: float, rate: float = 0.1) -> float:
    """Calculates tax for a given amount and rate."""
    return amount * rate

# 3. Define a Resource (Static or dynamic data)
@mcp.resource("memo://company-policy")
def get_policy() -> str:
    return "All expenses must be submitted within 30 days."

# 4. Run the server
if __name__ == "__main__":
    mcp.run(transport="stdio")