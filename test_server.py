#!/usr/bin/env python3
"""
Test script for Xiaozhi Vision MCP Server
"""

import asyncio
import json
import sys
from pathlib import Path

# Add current directory to path
sys.path.insert(0, str(Path(__file__).parent))

from server import analyze_image_with_bedrock, encode_image


async def test_image_analysis():
    """Test image analysis functionality."""
    print("🧪 Testing Xiaozhi Vision MCP Server\n")

    # You need to provide a test image path
    test_image = input("Enter path to test image (or press Enter to skip): ").strip()

    if not test_image:
        print("⚠️  No test image provided. Skipping analysis test.")
        return

    if not Path(test_image).exists():
        print(f"❌ Image not found: {test_image}")
        return

    print(f"\n📸 Testing with image: {test_image}")

    # Test 1: Encode image
    print("\n1️⃣  Testing image encoding...")
    try:
        image_data, media_type = encode_image(test_image)
        print(f"✅ Image encoded successfully")
        print(f"   Media type: {media_type}")
        print(f"   Data size: {len(image_data)} bytes")
    except Exception as e:
        print(f"❌ Encoding failed: {e}")
        return

    # Test 2: Analyze image
    print("\n2️⃣  Testing image analysis with Bedrock...")
    test_prompt = "Describe what you see in this image in detail."

    try:
        result = await analyze_image_with_bedrock(
            image_path=test_image,
            prompt=test_prompt,
            max_tokens=1024
        )
        print(f"✅ Analysis completed successfully")
        print(f"\n📝 Result:\n{result}\n")
    except Exception as e:
        print(f"❌ Analysis failed: {e}")
        return

    print("\n✨ All tests passed!")


async def test_configuration():
    """Test configuration and credentials."""
    import os
    from dotenv import load_dotenv

    print("🔧 Testing configuration...\n")

    load_dotenv()

    required_vars = {
        "AWS_BEARER_TOKEN_BEDROCK": os.getenv("AWS_BEARER_TOKEN_BEDROCK"),
        "AWS_REGION": os.getenv("AWS_REGION"),
        "BEDROCK_MODEL_ID": os.getenv("BEDROCK_MODEL_ID")
    }

    all_ok = True
    for var_name, var_value in required_vars.items():
        if var_value:
            # Mask sensitive data
            if "TOKEN" in var_name:
                display_value = var_value[:20] + "..." if len(var_value) > 20 else var_value
            else:
                display_value = var_value
            print(f"✅ {var_name}: {display_value}")
        else:
            print(f"❌ {var_name}: Not set")
            all_ok = False

    print()
    return all_ok


async def main():
    """Run all tests."""
    print("=" * 60)
    print("  Xiaozhi Vision MCP Server - Test Suite")
    print("=" * 60)
    print()

    # Test configuration
    config_ok = await test_configuration()

    if not config_ok:
        print("⚠️  Some configuration variables are missing.")
        print("   Please check your .env file.")
        return

    print("=" * 60)
    print()

    # Test image analysis
    await test_image_analysis()


if __name__ == "__main__":
    asyncio.run(main())
