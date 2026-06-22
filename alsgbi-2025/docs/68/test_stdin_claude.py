#!/usr/bin/env python3
"""
Test Claude with stdin input method
"""

import subprocess

def test_stdin_claude(prompt="2+2", timeout=10):
    """Test Claude with stdin"""
    print(f"Testing Claude with stdin: {prompt[:50]}...")
    
    try:
        result = subprocess.run([
            "/Users/scsoc/.claude/local/claude",
            "--dangerously-skip-permissions",
            "-p"
        ], 
        input=prompt,
        capture_output=True,
        text=True,
        timeout=timeout
        )
        
        if result.returncode == 0:
            response = result.stdout.strip()
            print(f"✅ Success: {response}")
            return True
        else:
            print(f"❌ Error: {result.stderr}")
            return False
            
    except subprocess.TimeoutExpired:
        print("⏰ Timeout")
        return False
    except Exception as e:
        print(f"❌ Exception: {e}")
        return False

if __name__ == "__main__":
    # Test simple query
    test_stdin_claude("2+2", 5)
    
    # Test Algeria query
    algeria_prompt = """Find laparoscopic surgery data for Algeria:

1. Annual laparoscopic procedures performed
2. Percentage of surgeries that are laparoscopic  
3. Number of trained laparoscopic surgeons
4. Most recent year of data

Search medical journals, health ministry reports, WHO data. Provide specific numbers with sources if available, or reasonable estimates marked clearly as estimates."""
    
    print("\n" + "="*50)
    test_stdin_claude(algeria_prompt, 45)