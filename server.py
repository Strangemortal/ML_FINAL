import http.server
import socketserver
import webbrowser
import os

PORT = 8000

Handler = http.server.SimpleHTTPRequestHandler

def run_server():
    # Ensure we are serving from the directory containing dashboard.html
    # If run from src, move up
    if not os.path.exists("dashboard.html") and os.path.exists("../dashboard.html"):
        os.chdir("..")
        
    print(f"Serving dashboard at http://localhost:{PORT}/dashboard.html")
    
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print("Server started. Press Ctrl+C to stop.")
        # Open browser automatically
        webbrowser.open(f"http://localhost:{PORT}/dashboard.html")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")

if __name__ == "__main__":
    run_server()
