import socket,threading,sys
log=sys.argv[2]
def h(c):
    try:
        d=c.recv(65536).decode('latin1');l=d.split('\r\n')[0]
        open(log,'a').write(l+'\n')
        if l.startswith('CONNECT'):c.sendall(b'HTTP/1.1 502 Bad Gateway\r\n\r\n')
        else:
            import urllib.request
            u=l.split(' ')[1]
            try:
                b=urllib.request.urlopen(u,timeout=5).read();c.sendall(b'HTTP/1.1 200 OK\r\nContent-Type: text/html\r\nContent-Length: '+str(len(b)).encode()+b'\r\nConnection: close\r\n\r\n'+b)
            except Exception as e:c.sendall(b'HTTP/1.1 502 x\r\n\r\n')
    except Exception:pass
    c.close()
s=socket.socket();s.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1);s.bind(('127.0.0.1',int(sys.argv[1])));s.listen(50)
while True:
    c,_=s.accept();threading.Thread(target=h,args=(c,),daemon=True).start()
