import http.server,sys,json
class H(http.server.BaseHTTPRequestHandler):
    def do_GET(s):
        open(sys.argv[2],'a').write(json.dumps(dict(s.headers))+"\n")
        s.send_response(200);s.send_header('Content-Type','text/html');s.end_headers();s.wfile.write(b'<html><body>ok</body></html>')
    def log_message(s,*a):pass
http.server.HTTPServer(('127.0.0.1',int(sys.argv[1])),H).serve_forever()
