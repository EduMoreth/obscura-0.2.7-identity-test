import http.server,sys,json
LOG=sys.argv[2]
PROBE=open('site/probe.html','rb').read()
class H(http.server.BaseHTTPRequestHandler):
    def do_GET(s):
        h=s.headers
        open(LOG,'a').write(json.dumps({"path":s.path,"ua":h.get('user-agent'),"ch":h.get('sec-ch-ua'),"chp":h.get('sec-ch-ua-platform')})+"\n")
        if s.path=='/robots.txt': b=b"User-agent: *\nDisallow: /disallowed/\n";ct='text/plain'
        elif s.path.startswith('/probe'): b=PROBE;ct='text/html'
        elif s.path.startswith('/disallowed/'): b=b"<html><body><p id='x'>robots-reached</p></body></html>";ct='text/html'
        elif s.path=='/favicon.ico': s.send_response(404);s.end_headers();return
        else: b=b"<html><body><p id='x'>allowed-ok</p></body></html>";ct='text/html'
        s.send_response(200);s.send_header('Content-Type',ct);s.send_header('Content-Length',str(len(b)));s.end_headers();s.wfile.write(b)
    def log_message(s,*a):pass
http.server.ThreadingHTTPServer(('127.0.0.1',int(sys.argv[1])),H).serve_forever()
