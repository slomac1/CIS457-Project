from socket import *
import threading
from time import sleep
from threadSocketDispatcher import threadSocketDispatcher

# Server socket setup
serverPort = 12000
serverSocket = socket(AF_INET, SOCK_STREAM)
serverSocket.bind(('', serverPort))
serverSocket.settimeout(1)

# Initialize shared resources for client connections and messages
clientConnections = {}
clientMessages = []
running = threading.Event()
running.set()

# Start thread for handling incoming client connections
clientHandlerThread = threading.Thread(
    target=threadSocketDispatcher, 
    args=(serverSocket, running, clientConnections, clientMessages))
clientHandlerThread.start()

# Main loop for sending messages to connected clients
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
            # Sleep to slow down the loop while waiting for messages or connections
            sleep(0.1)
# User can interrupt the server with Ctrl+C to shut it down gracefully
except KeyboardInterrupt:
    print("Shutting server down.")
# Once shut down is started, clear the running event and 
# wait for the client handler thread to finish before closing the server socket
finally:
    running.clear()
    clientHandlerThread.join()
    serverSocket.close()
    print("Connection closed. Exiting server.")