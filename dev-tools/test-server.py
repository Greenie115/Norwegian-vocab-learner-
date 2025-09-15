#!/usr/bin/env python3
"""
Simple test server for the Norwegian Vocabulary Learner
Serves files locally for testing
"""

import http.server
import socketserver
import webbrowser
import os
import sys
from pathlib import Path

def start_test_server(port=8000):
    """Start a local test server"""
    
    # Change to the project directory
    script_dir = Path(__file__).parent
    os.chdir(script_dir)
    
    print(f"Starting test server on port {port}...")
    print(f"Serving files from: {script_dir}")
    
    class CustomHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
        def end_headers(self):
            # Add CORS headers for local development
            self.send_header('Access-Control-Allow-Origin', '*')
            self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
            self.send_header('Access-Control-Allow-Headers', '*')
            super().end_headers()
        
        def do_OPTIONS(self):
            self.send_response(200)
            self.end_headers()
    
    try:
        with socketserver.TCPServer(("", port), CustomHTTPRequestHandler) as httpd:
            url = f"http://localhost:{port}"
            print(f"Server running at {url}")
            print("Press Ctrl+C to stop the server")
            
            # Try to open browser automatically
            try:
                webbrowser.open(url)
                print(f"Opening browser to {url}")
            except:
                print(f"Please open your browser and go to {url}")
            
            httpd.serve_forever()
            
    except KeyboardInterrupt:
        print("\nServer stopped")
    except OSError as e:
        if "Address already in use" in str(e):
            print(f"Port {port} is already in use. Try a different port:")
            print(f"python3 {__file__} [port]")
        else:
            print(f"Error starting server: {e}")

if __name__ == "__main__":
    port = 8000
    if len(sys.argv) > 1:
        try:
            port = int(sys.argv[1])
        except ValueError:
            print("Invalid port number. Using default port 8000")
    
    start_test_server(port)