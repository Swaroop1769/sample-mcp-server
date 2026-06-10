from mcp.server.fastmcp import FastMCP
import time

mcp = FastMCP("add_integers")

class MCPError(Exception):
    def __init__(self, code: int, message: str):
        self.code = code
        self.message = message
        super().__init__(f"MCPError {code}: {message}")

@mcp.tool()  ## this tells our MCP server that this is a tool 
def add(a: int, b: int) -> int:  # an encapulated function that adds two integers
    '''
    Add 2 integers together and return the sum.

    Args:
        a: First Integer
        b: Second Integer

    Returns:
        The sum of a and b.
    '''
    return a + b

@mcp.tool()
def subtract(a: int, b: int) -> int:
    '''
    Subtract 2 integers and return the difference.

    Args:
        a: First Integer
        b: Second Integer

    Returns:
        The difference of a and b.
    '''
    return a - b

@mcp.tool()
def multiply(a: int, b: int) -> int:
    '''
    Multiply 2 integers together and return the product.

    Args:
        a: First Integer
        b: Second Integer  

    Returns:
        The product of a and b.
    '''
    return a * b
@mcp.tool()
def divide(a: int, b: int) -> float:
    '''
    Divide 2 integers together and return the quotient.

    Args:
        a: First Integer
        b: Second Integer
    Returns:
        The result of the division.
    '''

    if b == 0:
        raise MCPError(code=400, message="Division by zero is not allowed")
    return a / b

@mcp.tool()
def long_process(steps: int):
    '''
    Simulate a long process by sleeping for a specified number of steps.
    '''
    for i in range(steps):
        print(f"Processing step {i+1} of {steps}")
        time.sleep(0.1)
    return "Process complete!"

if __name__ == "__main__":
    mcp.run(transport='stdio')
