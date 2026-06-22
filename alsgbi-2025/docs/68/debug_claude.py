#!/usr/bin/env python3
"""
Debug Claude CLI calls to understand timeout issues
"""

import subprocess
import time
import sys

def debug_claude_call(prompt, timeout=10):
    """Debug a single Claude call"""
    print(f"Testing prompt (timeout={timeout}s): {prompt[:50]}...")
    
    start_time = time.time()
    try:
        result = subprocess.run([
            "/Users/scsoc/.claude/local/claude",
            "--dangerously-skip-permissions",
            "-p",
            prompt
        ], 
        capture_output=True, 
        text=True, 
        timeout=timeout
        )
        
        end_time = time.time()
        duration = end_time - start_time
        
        print(f"✅ Completed in {duration:.1f}s")
        print(f"Return code: {result.returncode}")
        
        if result.returncode == 0:
            response = result.stdout.strip()
            print(f"Response length: {len(response)} chars")
            print(f"Response preview: {response[:200]}...")
            return True
        else:
            print(f"❌ Error: {result.stderr}")
            return False
            
    except subprocess.TimeoutExpired:
        end_time = time.time()
        duration = end_time - start_time
        print(f"⏰ Timeout after {duration:.1f}s")
        return False
    except Exception as e:
        end_time = time.time()
        duration = end_time - start_time
        print(f"❌ Exception after {duration:.1f}s: {e}")
        return False

def main():
    """Run progressive tests"""
    tests = [
        ("2+2", 5),
        ("Hello", 5), 
        ("What is Python?", 10),
        ("Algeria continent", 10),
        ("Algeria population", 15),
        ("Algeria healthcare brief", 20),
    ]
    
    print("=== Claude CLI Debug Tests ===\n")
    
    for prompt, timeout in tests:
        success = debug_claude_call(prompt, timeout)
        if not success:
            print(f"\n❌ Failed on: {prompt}")
            print("Stopping tests here.")
            break
        print()
        time.sleep(1)  # Brief pause between tests
    
    print("\n=== Debug Summary ===")
    print("If all simple tests pass but complex ones fail, Claude may be:")
    print("1. Taking longer to process complex queries")
    print("2. Encountering rate limits")
    print("3. Having issues with web search functionality")
    print("4. Network connectivity problems")

if __name__ == "__main__":
    main()