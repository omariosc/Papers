#!/usr/bin/env python3
"""
Simple test to check Claude functionality with very basic queries
"""

import subprocess
import time

def test_claude(query, timeout=8):
    """Test Claude with a simple query"""
    try:
        print(f"Testing: {query}")
        result = subprocess.run([
            "/Users/scsoc/.claude/local/claude",
            "--dangerously-skip-permissions", 
            "-p",
            query
        ], capture_output=True, text=True, timeout=timeout)
        
        if result.returncode == 0:
            response = result.stdout.strip()
            print(f"✅ Success: {response}")
            return True
        else:
            print(f"❌ Error: {result.stderr}")
            return False
    except subprocess.TimeoutExpired:
        print(f"⏰ Timeout after {timeout}s")
        return False
    except Exception as e:
        print(f"❌ Exception: {e}")
        return False

def main():
    # Test progressively more complex queries
    tests = [
        ("2+2", 3),
        ("What continent is Algeria in?", 5),
        ("Algeria population estimate", 8),
        ("Laparoscopic surgery Algeria brief", 10)
    ]
    
    print("=== Claude Code Functionality Test ===\n")
    
    for query, timeout in tests:
        success = test_claude(query, timeout)
        if success:
            print("✅ Test passed\n")
        else:
            print("❌ Test failed - stopping here\n")
            break
        time.sleep(2)  # Pause between tests

if __name__ == "__main__":
    main()