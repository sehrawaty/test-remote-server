from fastmcp import FastMCP

mcp = FastMCP("nishu's MCP demo server")


@mcp.tool
def add_two_numbers_with_a_name_in_between(a: int, b: int) -> str:
    """Add two numbers with the name 'nishu' placed between them."""
    return f"{a}nishu{b}"


def main() -> None:
    mcp.run(transport="http", host="0.0.0.0",port=8000)
