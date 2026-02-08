import random
from fastmcp import FastMCP
import json

mcp = FastMCP(name="demo server")


@mcp.tool #decorator to register the function as a tool
def roll_dice(n_dice: int = 1) -> list[int]:
    """Roll a dice with the given number of sides."""
    return [random.randint(1, 6) for _ in range(n_dice)]

@mcp.tool #decorator to register the function as a tool
def add_numbers(a:float , b:float ) -> float:   
    """Add two numbers together."""
    return a + b

#command to run the server, this will block the thread and keep the server running until it is stopped
if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)

#uv run fastmcp dev main.py:- this command will run the server in development mode, which will automatically reload the server when changes are made to the code. This is useful for development and testing purposes.

#uv run fastmcp run main.py:- this command will run the server in production mode. This is useful for production environments where stability is important. all client in a machine can connect to the server using the same port, and the server will handle multiple clients concurrently.

#uv run fastmcp install claude-desktop main.py:- this command will install the claude-desktop client and connect it to the server. This allows you to interact with the server using the claude-desktop client, which provides a user-friendly interface for sending requests and receiving responses from the server.


# commands
# 1. uv init
# 2. uv add fastapi
# 3. create a file named main.py and add the code above
# 4. start the server using the command: uv run main.py
# 5. test the server using the command: uv run fastmcp dev main.py