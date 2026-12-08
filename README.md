# EX01 Developing a Simple Webserver
## Date:

## AIM:
To develop a simple webserver to serve html pages and display the Windows Specifications of your Laptop.

## DESIGN STEPS:
### Step 1: 
HTML content creation.

### Step 2:
Design of webserver workflow.

### Step 3:
Implementation using Python code.

### Step 4:
Import the necessary modules.

### Step 5:
Define a custom request handler.

### Step 6:
Start an HTTP server on a specific port.

### Step 7:
Run the Python script to serve web pages.

### Step 8:
Serve the HTML pages.

### Step 9:
Start the server script and check for errors.

### Step 10:
Open a browser and navigate to http://127.0.0.1:8000 (or the assigned port).

## PROGRAM:
'''from http.server import BaseHTTPRequestHandler, HTTPServer
content="""
<!DOCTYPE html>
<html>
<head>
<title>My web sever</title>
</head>
<body>
<h1>TOP CYBER ATTACKS AROUND THE WORLD</h1>
<ol>
<li>Broken Access Control</li>
<li>SQL Injection</li>
<li>XSS</li>
<li>Denial of service</li>
<li>Phishing</li>
<li>ARP spoofing</li>
</ol>
</body>
</html>"""
class Myhandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("content-type","text/html")
        self.end_headers()
        self.wfile.write(content.encode())
sa=("",8000)
httpd=HTTPServer(sa,Myhandler)
httpd.serve_forever()'''

## OUTPUT:
![Alt text](Screenshot 2026-12-08 101744.png)
<img width="1532" height="726" alt="image" src="https://github.com/user-attachments/assets/d4986801-dfe7-4dfe-bf02-87fd683b6702" />

![Webserver output](Screenshot 2026-12-08 101808.png)
<img width="1532" height="726" alt="image" src="https://github.com/user-attachments/assets/15e86b34-1664-424e-ba6c-ec83a2c61fe2" />

## RESULT:
The program for implementing simple webserver is executed successfully.
