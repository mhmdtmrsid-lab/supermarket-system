#!/usr/bin/env python
"""Direct test of the fixed web app startup"""
import threading
import time
import requests
from app import create_app
from main import initialize_sample_data

print("="*80)
print("TESTING FIXED WEB APP STARTUP")
print("="*80)

# Create app
print("\n[1] Creating Flask app...")
app = create_app()
initialize_sample_data(app)
print("  ✓ App created and initialized")

# Start server in a thread
print("\n[2] Starting server in background thread...")

server_started = threading.Event()
server_error = None

def run_server():
    global server_error
    try:
        print("  - Server thread: Starting Flask app.run()...")
        app.run(
            debug=False,
            host='127.0.0.1',
            port=5000,
            threaded=True,
            use_reloader=False
        )
    except Exception as e:
        server_error = e
        print(f"  ✗ Server thread error: {e}")
    finally:
        server_started.set()

# Run in daemon thread
server_thread = threading.Thread(target=run_server, daemon=True)
server_thread.start()

print("  - Waiting for server to boot...")
time.sleep(3)

# Test connection
print("\n[3] Testing server connection...")
try:
    print("  - Sending GET http://127.0.0.1:5000/...")
    start = time.time()
    response = requests.get('http://127.0.0.1:5000/', timeout=5)
    elapsed = time.time() - start
    
    print(f"  ✓ Connected!")
    print(f"  ✓ Status: {response.status_code}")
    print(f"  ✓ Response time: {elapsed*1000:.1f}ms")
    print(f"  ✓ Response size: {len(response.text)} bytes")
    print("\n✓✓✓ FIXED WEB APP WORKS ✓✓✓")
    
except requests.exceptions.ConnectionError:
    print(f"  ✗ Connection failed - server not responding")
    print(f"  ✗ Server error: {server_error}")
    print("\n✗ Server failed to start")
except requests.exceptions.Timeout:
    print(f"  ✗ Request timed out (5 seconds)")
    print("\n✗ Server appears to be hanging")
except Exception as e:
    print(f"  ✗ Error: {e}")

print("\n" + "="*80)
