from fastapi import FastAPI
from mcp.server.fastapi import FastAPIMCP
from datetime import datetime

app = FastAPI()
mcp = FastAPIMCP(app, name="remote-python-mcp", version="1.0.0")


@mcp.tool()
async def get_time() -> str:
    """Return current server time."""
    return datetime.utcnow().isoformat()


@mcp.tool()
async def echo(message: str) -> str:
    """Echo a message."""
    return f"Echo: {message}"


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
