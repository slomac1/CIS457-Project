import threading
from socket import *

def receiveMessages(sock, addr, running, clientMessages, clientConnections):
    while running.is_set():
        # Continuously listen for incoming messages from the socket
        try:
            receivingMessage = sock.recvfrom(2048)
            clientMessages.append((sock, receivingMessage[0].decode()))
        except timeout:
            continue
        # Listener closes if an error occurs
        except:
            clientConnections.pop(addr, None)
            sock.close()
            print("Connection has been closed.")
            break
    if addr in clientConnections:
        clientConnections.pop(addr, None)
        sock.close()
    print(f"Socket listener has been closed for {addr}.")