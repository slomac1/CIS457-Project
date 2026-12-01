from socket import *
import threading
from time import sleep
from threadConnectionWorker import threadSocketDispatcher

# Server socket setup
serverPort = 12000
serverSocket = socket(AF_INET, SOCK_STREAM)
serverSocket.bind(('', serverPort))
serverSocket.settimeout(1)

clientConnections = {}
clientMessages = []
running = threading.Event()
running.set()
        
clientHandlerThread = threading.Thread(
    target=threadSocketDispatcher, 
    args=(serverSocket, running, clientConnections, clientMessages))
clientHandlerThread.start()

try:
    while running.is_set():
        if len(clientMessages) > 0 and len(clientConnections) > 0:
            for client in clientConnections:
                if clientMessages[0][0] != clientConnections[client]:
                    try:
                        clientConnections[client].send(clientMessages[0][1].encode())
                    except:
                        print(f"Error occurred while sending message to {client}.")
            clientMessages.pop(0)
        else:
            sleep(0.1)
except KeyboardInterrupt:
    print("Server shutting down.")
finally:
    running.clear()
    clientHandlerThread.join()
    print("Client handler thread has been joined successfully.")
    serverSocket.close()
    print("Connection closed. Exiting server.")