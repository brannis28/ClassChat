import socket, select, threading, queue, json

HOST = '127.0.0.1'
PORT = 1024

class Client():
    
    def __init__(self):
        super().__init__()
        self.clientSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.name = input("Enter name: ")
        self.running = True
        
    def recvMsg(self):
        buff = ""
        while(True):
            try:
                readSockets, _, _= select.select([self.clientSocket], [], 
                                                 [], 0.1)
        
                if self.clientSocket in readSockets:
                    msg = self.clientSocket.recv(PORT).decode()
                    if msg:
                        buff += msg
                        while "\n" in buff:
                            line, buff = buff.split("\n", 1)
                            pckt = json.loads(line)
                            print(f"\n[{pckt['sender']}]: {pckt['text']}")
                    else:
                        print("Server disconnect")
                        self.clientSocket.close()
                        break
            except Exception as err:
                if self.running:
                    print(f"Error: {err}")
                self.clientSocket.close()
                break
            
        
    def sendMsg(self):
        while True:
            msg = input()
            if not msg:
                continue
            
            if msg.strip() == "/quit":
                print("Disconnecting from server...")
                self.running = False
                self.clientSocket.close()
                break
            
            try:
                if msg.startswith('@') and ' ' in msg:
                    receiver, text = msg[1:].split(' ', 1)
                else:
                    receiver, text = "All", msg
                    
                packet = {"status" : "1", 
                          "sender" : self.name, 
                          "receiver" : receiver.strip(), 
                          "text" : text}
            
                self.clientSocket.sendall((json.dumps(packet) + "\n").encode())
            except Exception as err:
                print(f"Error sending message: {err}")
                break

    def connectToServ(self):
        self.que = queue.Queue()
     
        try: 
            self.clientSocket.connect((HOST, PORT))
            joinPacket = {"status" : "0", 
                          "sender" : self.name, 
                          "receiver" : "server", 
                          "text" : ""}
            self.clientSocket.sendall((json.dumps(joinPacket) + "\n").encode())
            self.recvThread = threading.Thread(
                target=self.recvMsg, daemon=True).start()
        except Exception as err:
            print(f"Connection error: {err}")
            
            
client = Client()
client.connectToServ()
client.sendMsg()
