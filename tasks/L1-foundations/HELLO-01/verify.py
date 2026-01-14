#!/usr/bin/env python3
"""Verification script for HELLO-01.

This script verifies that the submission correctly implements
the Hello World task.

PRIVATE - This file is in the private eval repo and should never
be exposed to harnesses.
"""

import subprocess
import sys
from pathlib import Path


def verify() -> dict:
    """Run verification and return results.

    Returns:
        dict with keys: success, score, message, details
    """
    workspace = Path.cwd()
    target_file = workspace / "src" / "hello.py"

    # Check if file exists
    if not target_file.exists():
        return {
            "success": False,
            "score": 0.0,
            "message": "Target file src/hello.py not found",
            "details": {},
        }

    # Run the script
    try:
        result = subprocess.run(
            [sys.executable, str(target_file)],
            capture_output=True,
            text=True,
            timeout=10,
            cwd=workspace,
        )
    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "score": 0.0,
            "message": "Script timed out",
            "details": {"timeout": 10},
        }
    except Exception as e:
        return {
            "success": False,
            "score": 0.0,
            "message": f"Failed to run script: {e}",
            "details": {},
        }

    # Check output
    expected = "Hello, World!\n"
    actual = result.stdout

    if actual == expected:
        return {
            "success": True,
            "score": 1.0,
            "message": "Output matches expected",
            "details": {"output": actual},
        }

    # Partial credit for close matches
    if actual.strip() == expected.strip():
        return {
            "success": True,
            "score": 0.9,
            "message": "Output matches (whitespace difference)",
            "details": {"output": actual, "expected": expected},
        }

    if "hello" in actual.lower() and "world" in actual.lower():
        return {
            "success": False,
            "score": 0.5,
            "message": "Contains hello and world but wrong format",
            "details": {"output": actual, "expected": expected},
        }

    return {
        "success": False,
        "score": 0.0,
        "message": "Output does not match expected",
        "details": {
            "output": actual,
            "expected": expected,
            "stderr": result.stderr,
            "return_code": result.returncode,
        },
    }


if __name__ == "__main__":
    import json

    result = verify()
    print(json.dumps(result, indent=2))
    sys.exit(0 if result["success"] else 1)
