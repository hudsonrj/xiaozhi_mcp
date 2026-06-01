#!/usr/bin/env python3
"""
MCP Server for Image Analysis using Claude Sonnet 4.6 via AWS Bedrock
"""

import asyncio
import base64
import json
import os
from pathlib import Path
from typing import Any, Optional

import httpx
from dotenv import load_dotenv
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent, ImageContent, EmbeddedResource
from PIL import Image
import io

# Load environment variables
load_dotenv()

# AWS Bedrock Configuration
AWS_BEARER_TOKEN = os.getenv("AWS_BEARER_TOKEN_BEDROCK")
AWS_REGION = os.getenv("AWS_REGION", "us-east-1")
BEDROCK_MODEL_ID = os.getenv("BEDROCK_MODEL_ID", "us.anthropic.claude-sonnet-4-6")

# Bedrock API endpoint
BEDROCK_ENDPOINT = f"https://bedrock-runtime.{AWS_REGION}.amazonaws.com/model/{BEDROCK_MODEL_ID}/invoke"

# Initialize MCP server
app = Server("xiaozhi-vision-mcp")


def encode_image(image_path: str) -> tuple[str, str]:
    """
    Encode image to base64 and determine media type.

    Args:
        image_path: Path to the image file

    Returns:
        Tuple of (base64_data, media_type)
    """
    try:
        with Image.open(image_path) as img:
            # Convert to RGB if necessary
            if img.mode in ('RGBA', 'LA', 'P'):
                img = img.convert('RGB')

            # Resize if too large (max 5MB for Bedrock)
            max_size = (2048, 2048)
            img.thumbnail(max_size, Image.Resampling.LANCZOS)

            # Save to bytes
            buffer = io.BytesIO()
            format_map = {
                '.jpg': 'JPEG',
                '.jpeg': 'JPEG',
                '.png': 'PNG',
                '.gif': 'GIF',
                '.webp': 'WEBP'
            }

            ext = Path(image_path).suffix.lower()
            img_format = format_map.get(ext, 'JPEG')
            img.save(buffer, format=img_format)

            # Encode to base64
            image_data = base64.b64encode(buffer.getvalue()).decode('utf-8')

            # Determine media type
            media_type = f"image/{img_format.lower()}"
            if media_type == "image/jpg":
                media_type = "image/jpeg"

            return image_data, media_type

    except Exception as e:
        raise ValueError(f"Error encoding image: {str(e)}")


async def analyze_image_with_bedrock(
    image_path: str,
    prompt: str,
    max_tokens: int = 4096
) -> str:
    """
    Analyze an image using Claude Sonnet 4.6 via AWS Bedrock.

    Args:
        image_path: Path to the image file
        prompt: Analysis prompt/question
        max_tokens: Maximum tokens in response

    Returns:
        Analysis result from Claude
    """
    if not AWS_BEARER_TOKEN:
        raise ValueError("AWS_BEARER_TOKEN_BEDROCK not configured")

    # Encode image
    image_data, media_type = encode_image(image_path)

    # Prepare request payload for Bedrock
    payload = {
        "anthropic_version": "bedrock-2023-05-31",
        "max_tokens": max_tokens,
        "messages": [
            {
                "role": "user",
                "content": [
                    {
                        "type": "image",
                        "source": {
                            "type": "base64",
                            "media_type": media_type,
                            "data": image_data
                        }
                    },
                    {
                        "type": "text",
                        "text": prompt
                    }
                ]
            }
        ]
    }

    # Make request to Bedrock
    headers = {
        "Authorization": f"Bearer {AWS_BEARER_TOKEN}",
        "Content-Type": "application/json",
        "Accept": "application/json"
    }

    async with httpx.AsyncClient(timeout=300.0) as client:
        try:
            response = await client.post(
                BEDROCK_ENDPOINT,
                json=payload,
                headers=headers
            )
            response.raise_for_status()

            result = response.json()

            # Extract text from response
            if "content" in result and len(result["content"]) > 0:
                return result["content"][0]["text"]
            else:
                return json.dumps(result, indent=2)

        except httpx.HTTPStatusError as e:
            error_detail = e.response.text if e.response else str(e)
            raise Exception(f"Bedrock API error ({e.response.status_code}): {error_detail}")
        except Exception as e:
            raise Exception(f"Error calling Bedrock: {str(e)}")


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

    # Validate image path
    if not Path(image_path).exists():
        raise ValueError(f"Image file not found: {image_path}")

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


async def main():
    """Run the MCP server."""
    async with stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            app.create_initialization_options()
        )


if __name__ == "__main__":
    asyncio.run(main())
