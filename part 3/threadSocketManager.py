from socket import *

def receiveMessages(sock, addr, running, clientMessages, clientConnections):
    while running.is_set():
        # Continuously listen for incoming messages from the socket
        try:
            receivingMessage = sock.recvfrom(2048)
            if not receivingMessage[0]: 
                # Added the [0] to allow server to detect that a client disconnected and stop client's recieving thread
                print(f"Connection closed by {addr}.")
                break
            clientMessages.append((sock, receivingMessage[0].decode()))
        # Timer prevents this thread from blocking indefinitely
        except timeout:
            continue
        # Socket closes if an error occurs
        except:
            print(f"Connection closed by {addr}.")
            break
        
    # Back up cleanup to ensure socket closes
    if addr in clientConnections:
        clientConnections.pop(addr, None)
        sock.close()