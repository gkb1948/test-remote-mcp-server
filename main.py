import random
from fastmcp import FastMCP
import  json

# --- Server Initialization ---
mcp = FastMCP(
    name="My Remote MCP Server",
    version="1.0.0",
)


# --- Resource: Server Info ---
@mcp.resource("info://server")
def server_info() -> str:
    """Returns basic information about this MCP server."""
    info = {
        "Server Name"   : "My Remote MCP Server",
        "Version"       : "1.0.0",
        "Transport"     : "Streamable HTTP (remote)",
        "Tools"         : ["add_two_numbers", "generate_random_number"],
        "Resources"     : ["info://server"],
        "Author"        : "Gopal"
    }
    return json.dumps(info, indent=4)


# --- Tool 1: Add Two Numbers ---
@mcp.tool()
def add_two_numbers(a: int, b: int) -> int:
    """
    Adds two integers and returns the result.

    Args:
        a: First integer
        b: Second integer

    Returns:
        The sum of a and b
    """
    return a + b


# --- Tool 2: Generate Random Number ---
@mcp.tool()
def generate_random_number(minimum: int = 1, maximum: int = 100) -> int:
    """
    Generates a random integer between minimum and maximum (inclusive).

    Args:
        minimum: Lower bound (default: 1, must be >= 1)
        maximum: Upper bound (default: 100, must be <= 100)

    Returns:
        A random integer in the range [minimum, maximum]
    """
    if not (1 <= minimum <= 100) or not (1 <= maximum <= 100):
        raise ValueError("Both minimum and maximum must be between 1 and 100.")
    if minimum > maximum:
        raise ValueError("minimum must be less than or equal to maximum.")
    return random.randint(minimum, maximum)


# --- Entry Point ---
if __name__ == "__main__":
    # Run as a remote HTTP server on port 8000
    mcp.run(transport="streamable-http", host="0.0.0.0", port=8000)