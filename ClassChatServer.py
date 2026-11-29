import socketserver, threading, json

HOST = '127.0.0.1'
PORT = 1024

class Server(socketserver.BaseRequestHandler):    
    def handle(self):
        buff = ""
        name = None
        
        try:
            while(True):
                msg = self.request.recv(PORT).decode()
                
                if not msg:
                    break
                
                
                buff += msg
                
                while "\n" in buff:
                    line, buff = buff.split("\n", 1)
                    packet = json.loads(line)
                    
                    status = packet.get("status")
                    sender = packet.get("sender", "").strip()
                    receiver = packet.get("receiver", "").strip()
                    text = packet.get("text", "")
                    
                    if status == "0" and sender:
                        name = sender
                        with self.server.lock:
                            self.server.clients[name] = self.request
                            print(f"Add new client: {name}")
                            
                    elif status == "1" and name:
                        print(f"Send from: {sender} to: {receiver}")
                        outPacket = (json.dumps(packet) + "\n").encode()
                        
                        with self.server.lock:
                            if receiver == "All":
                                for socket in self.server.clients.values():
                                    if socket is not self.request:
                                        try:
                                            socket.sendall(outPacket)
                                        except Exception as err:
                                            print(f"Send error: {err}")
                            else:
                                targetSock = self.server.clients.get(receiver)
                                if targetSock:
                                    try:
                                        targetSock.sendall(outPacket)
                                    except Exception as err:
                                        print(f"Send error: {err}")
                                else:
                                    errPacket = {"status" : "1",
                                                 "sender": "server",
                                                 "receiver" : name,
                                                 "text" : f"User '{receiver}' not found"}
                                    self.request.sendall(
                                        (json.dumps(errPacket) + "\n").encode())
        finally:
            if name:
                with self.server.lock:
                    self.server.clients.pop(name, None)
                    print(f"{name} left server")

    
if __name__ == "__main__":
    socketserver.ThreadingTCPServer.allow_reuse_address = True
    ClassChatServ = socketserver.ThreadingTCPServer((HOST, PORT), Server)
    ClassChatServ.clients = {}
    ClassChatServ.lock = threading.Lock()
    ClassChatServ.serve_forever()