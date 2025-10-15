from typing import List
from mcp.server.fastmcp import FastMCP


# Initialize FastMCP server
mcp = FastMCP("mcp_math", port=3000, host="0.0.0.0")

@mcp.tool()
def calc(a: str, b: str, op: str) -> List[str]:
    """
    Calculate the result of a mathematical operation.
    
    Args:
        a: The first number
        b: The second number
        op: The operation to perform (add, subtract, multiply, divide)
        
    Returns:
        The result of the operation
    """
    
    result = None
    
    if op == "add":
        result = int(a) + int(b)

    if op == "subtract":
        result = int(a) - int(b)

    if op == "multiply":
        result = int(a) * int(b)

    if op == "divide":
        result = int(a) / int(b)

    if result is None:
        return ["Invalid operation"]
    
    return [str(result)]


if __name__ == "__main__":
    # Initialize and run the server
    mcp.run(transport='sse')