#!/usr/bin/env python3
"""
WebSocket Bridge for Xiaozhi Vision MCP Server
Connects the MCP server to Xiaozhi's WebSocket endpoint
"""

import asyncio
import json
import os
from typing import Any

import websockets
from dotenv import load_dotenv
from mcp.server import Server
from mcp.types import Tool, TextContent

# Import from main server
from server import analyze_image_with_bedrock, encode_image

# Load environment variables
load_dotenv()

# Xiaozhi WebSocket endpoint
XIAOZHI_ENDPOINT = os.getenv(
    "XIAOZHI_ENDPOINT",
    "wss://api.xiaozhi.me/mcp/?token=eyJhbGciOiJFUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VySWQiOjYxOTY1NiwiYWdlbnRJZCI6MTk1MTIxNiwiZW5kcG9pbnRJZCI6ImFnZW50XzE5NTEyMTYiLCJwdXJwb3NlIjoibWNwLWVuZHBvaW50IiwiaWF0IjoxNzgwMzE4MDM2LCJleHAiOjE4MTE4NzU2MzZ9.Nn18b7k9TuKL-8zAdyyhaCVJg_ecRjgqhPDnq-rd3gLvbFBh-DPLqrQO8OaQFGQB245nzjciOHJUuujiOE_85Q"
)

# Initialize MCP server
app = Server("xiaozhi-vision-mcp")


@app.list_tools()
async def list_tools() -> list[Tool]:
    """List available tools for image analysis."""
    return [
        Tool(
            name="analyze_image",
            description=(
                "Analyze an image using Claude Sonnet 4.6 via AWS Bedrock. "
                "Supports various image formats (JPEG, PNG, GIF, WebP). "
                "Can answer questions about the image content, identify objects, "
                "read text, describe scenes, and more."
            ),
            inputSchema={
                "type": "object",
                "properties": {
                    "image_path": {
                        "type": "string",
                        "description": "Path to the image file to analyze"
                    },
                    "prompt": {
                        "type": "string",
                        "description": (
                            "Question or instruction about the image. "
                            "Examples: 'What's in this image?', 'Read any text you see', "
                            "'Describe the scene in detail'"
                        )
                    },
                    "max_tokens": {
                        "type": "integer",
                        "description": "Maximum tokens in the response (default: 4096)",
                        "default": 4096
                    }
                },
                "required": ["image_path", "prompt"]
            }
        )
    ]


@app.call_tool()
async def call_tool(name: str, arguments: Any) -> list[TextContent]:
    """Handle tool calls for image analysis."""

    if name != "analyze_image":
        raise ValueError(f"Unknown tool: {name}")

    # Extract arguments
    image_path = arguments.get("image_path")
    prompt = arguments.get("prompt")
    max_tokens = arguments.get("max_tokens", 4096)

    if not image_path:
        raise ValueError("image_path is required")
    if not prompt:
        raise ValueError("prompt is required")

    try:
        # Analyze image
        result = await analyze_image_with_bedrock(
            image_path=image_path,
            prompt=prompt,
            max_tokens=max_tokens
        )

        return [
            TextContent(
                type="text",
                text=result
            )
        ]

    except Exception as e:
        return [
            TextContent(
                type="text",
                text=f"Error analyzing image: {str(e)}"
            )
        ]


async def websocket_bridge():
    """Bridge between MCP server and Xiaozhi WebSocket endpoint."""

    print(f"🔌 Connecting to Xiaozhi endpoint...")
    print(f"   {XIAOZHI_ENDPOINT[:60]}...")

    try:
        async with websockets.connect(
            XIAOZHI_ENDPOINT,
            ping_interval=30,
            ping_timeout=10,
            close_timeout=10
        ) as websocket:

            print("✅ Connected to Xiaozhi!")
            print("🎧 Listening for requests...\n")

            # Send server info
            init_message = {
                "jsonrpc": "2.0",
                "method": "initialize",
                "params": {
                    "protocolVersion": "2024-11-05",
                    "capabilities": {
                        "tools": {}
                    },
                    "serverInfo": {
                        "name": "xiaozhi-vision-mcp",
                        "version": "0.1.0"
                    }
                }
            }

            await websocket.send(json.dumps(init_message))
            print(f"📤 Sent initialization: {init_message}")

            # Listen for messages
            async for message in websocket:
                try:
                    data = json.loads(message)
                    print(f"\n📨 Received: {json.dumps(data, indent=2)}")

                    # Handle different message types
                    if "method" in data:
                        method = data["method"]

                        if method == "tools/list":
                            tools = await list_tools()
                            response = {
                                "jsonrpc": "2.0",
                                "id": data.get("id"),
                                "result": {
                                    "tools": [
                                        {
                                            "name": tool.name,
                                            "description": tool.description,
                                            "inputSchema": tool.inputSchema
                                        }
                                        for tool in tools
                                    ]
                                }
                            }
                            await websocket.send(json.dumps(response))
                            print(f"📤 Sent tools list")

                        elif method == "tools/call":
                            tool_name = data["params"]["name"]
                            arguments = data["params"].get("arguments", {})

                            try:
                                result = await call_tool(tool_name, arguments)
                                response = {
                                    "jsonrpc": "2.0",
                                    "id": data.get("id"),
                                    "result": {
                                        "content": [
                                            {
                                                "type": content.type,
                                                "text": content.text
                                            }
                                            for content in result
                                        ]
                                    }
                                }
                            except Exception as e:
                                response = {
                                    "jsonrpc": "2.0",
                                    "id": data.get("id"),
                                    "error": {
                                        "code": -32603,
                                        "message": str(e)
                                    }
                                }

                            await websocket.send(json.dumps(response))
                            print(f"📤 Sent tool result")

                        else:
                            print(f"⚠️  Unknown method: {method}")

                    else:
                        print(f"⚠️  Unknown message format")

                except json.JSONDecodeError as e:
                    print(f"❌ JSON decode error: {e}")
                except Exception as e:
                    print(f"❌ Error handling message: {e}")

    except websockets.exceptions.WebSocketException as e:
        print(f"❌ WebSocket error: {e}")
    except Exception as e:
        print(f"❌ Connection error: {e}")


async def main():
    """Run the WebSocket bridge."""
    print("=" * 60)
    print("  Xiaozhi Vision MCP - WebSocket Bridge")
    print("=" * 60)
    print()

    # Check credentials
    from server import AWS_BEARER_TOKEN
    if not AWS_BEARER_TOKEN:
        print("❌ AWS_BEARER_TOKEN_BEDROCK not configured!")
        print("   Please set it in .env or credentials.env")
        return

    print("✅ AWS credentials configured")
    print()

    # Keep reconnecting
    while True:
        try:
            await websocket_bridge()
        except KeyboardInterrupt:
            print("\n👋 Shutting down...")
            break
        except Exception as e:
            print(f"❌ Error: {e}")
            print("🔄 Reconnecting in 5 seconds...")
            await asyncio.sleep(5)


if __name__ == "__main__":
    asyncio.run(main())
