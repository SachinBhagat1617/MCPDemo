import random
from fastmcp import FastMCP

#Create a FastMCP instance
mcp = FastMCP(name="DemoMCP Server")

@mcp.tool
def roll_dice(n_dice: int=1)-> list[int]:
    """Roll n six-sided dice and return the results as a list."""
    return [random.randint(1, 6) for _ in range(n_dice)]

@mcp.tool
def add_numbers(a:float, b:float) -> float:
    """Return the sum of two numbers."""
    return a + b

if __name__ == "__main__":
    mcp.run()
