#!/usr/bin/env python
"""Test the new run_server.py entry point"""
import subprocess
import threading
import time
import requests
import signal
import os

print("="*80)
print("TESTING SIMPLIFIED run_server.py")
print("="*80)

# Start the server in a subprocess
print("\n[1] Starting server from run_server.py...")
process = subprocess.Popen(
    [' python', 'run_server.py'],
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True,
    shell=True,
    cwd='d:\\Project of Alg\\supermarket-system'
)

print("  - Server process started (PID: {})".format(process.pid))

# Give it time to start
print("  - Waiting 5 seconds for server to boot...")
time.sleep(5)

# Try to connect
print("\n[2] Testing server connection...")
try:
    print("  - Requesting http://127.0.0.1:5000/...")
    start = time.time()
    response = requests.get('http://127.0.0.1:5000/', timeout=10)
    elapsed = time.time() - start
    
    print(f"  ✓ Connected successfully!")
    print(f"  ✓ Status: {response.status_code}")
    print(f"  ✓ Response time: {elapsed:.3f}s")
    print(f"  ✓ Response size: {len(response.text)} bytes")
    
    if response.status_code == 200:
        print("\n✓✓✓ SERVER WORKS CORRECTLY ✓✓✓")
    else:
        print(f"\n⚠ Unexpected status code: {response.status_code}")
        
except requests.exceptions.ConnectionError as e:
    print(f"  ✗ Connection failed: {e}")
    print("\n✗ Server did NOT start properly")
except requests.exceptions.Timeout:
    print(f"  ✗ Request timed out (10 seconds)")
    print("\n✗ Server appears to be hanging")
except Exception as e:
    print(f"  ✗ Error: {e}")

# Kill the server
print("\n[3] Stopping server...")
try:
    os.kill(process.pid, signal.SIGTERM)
    process.wait(timeout=5)
    print("  ✓ Server stopped")
except:
    print("  - Force killing...")
    process.kill()

print("\n" + "="*80)
