#!/usr/bin/env python3
"""
MCP Server wrapper for Claude Desktop
"""

import asyncio
from weather import mcp

if __name__ == "__main__":
    asyncio.run(mcp.run())
