from http.server import BaseHTTPRequestHandler, HTTPServer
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
httpd.serve_forever()