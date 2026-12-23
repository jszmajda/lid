"""A proxy that connects to one model API and to nothing else. It prints every request, allowed or refused.

ALLOWED names the API's host and port. It defaults to Anthropic's."""
import os
import socket
import threading

ALLOWED = {os.environ.get("ALLOWED", "api.anthropic.com:443")}


def pipe(a, b):
    try:
        while data := a.recv(65536):
            b.sendall(data)
    except OSError:
        pass
    finally:
        for s in (a, b):
            try:
                s.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass


def serve(client):
    head = b""
    while b"\r\n\r\n" not in head and (data := client.recv(4096)):
        head += data
    words = head.split(b"\r\n")[0].decode(errors="replace").split()
    ok = len(words) > 1 and words[0] == "CONNECT" and words[1] in ALLOWED
    print("allowed" if ok else "REFUSED", *words[:2], flush=True)
    if not ok:
        client.sendall(b"HTTP/1.1 403 Forbidden\r\n\r\n")
        client.close()
        return
    host, port = words[1].split(":")
    up = socket.create_connection((host, int(port)))
    client.sendall(b"HTTP/1.1 200 OK\r\n\r\n")
    threading.Thread(target=pipe, args=(client, up), daemon=True).start()
    pipe(up, client)


s = socket.create_server(("", 3128))
while True:
    threading.Thread(target=serve, args=(s.accept()[0],), daemon=True).start()
