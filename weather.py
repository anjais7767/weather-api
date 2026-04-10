#!/usr/bin/env python3
"""
Simple MCP Weather Server
"""

from mcp.server.fastmcp import FastMCP

app = FastMCP("weather")

@app.tool()
def get_weather(location: str) -> str:
    """Get weather for a location"""
    return f"Weather in {location}: 72°F and sunny"

if __name__ == "__main__":
    import asyncio
    asyncio.run(app.run())