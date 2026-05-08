#!/usr/bin/env python
"""Test main.py menu interactively"""
import subprocess
import time
import sys

print("="*80)
print("TESTING MAIN.PY WITH MENU AUTOMATION")
print("="*80)

# Start main.py and send option 5 (exit) after seeing menu
print("\n[1] Starting main.py...")
print("  - Sending menu choice: 5 (Exit)")

process = subprocess.Popen(
    [sys.executable, 'main.py'],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True,
    cwd='d:\\Project of Alg\\supermarket-system'
)

# Give it time to print menu
time.sleep(2)

# Send exit choice
print("  - Sending choice to stdin...")
process.stdin.write('5\n')
process.stdin.flush()

# Wait for process to finish
try:
    stdout, stderr = process.communicate(timeout=5)
    
    print("\n[2] Output from main.py:")
    print("-" * 80)
    if stdout:
        lines = stdout.split('\n')
        for line in lines[-20:]:  # Last 20 lines
            if line.strip():
                print(line)
    print("-" * 80)
    
    if process.returncode == 0:
        print("\n✓ main.py menu works correctly")
    else:
        print(f"\n⚠ main.py exited with code {process.returncode}")
        if stderr:
            print("\nErrors:")
            print(stderr)
            
except subprocess.TimeoutExpired:
    print("\n⚠ main.py took too long to respond (likely hung on menu)")
    process.kill()
except Exception as e:
    print(f"\n✗ Error: {e}")

print("\n" + "="*80)
