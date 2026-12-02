from socket import *
import threading
from threadSocketManager import receiveMessages

def threadSocketDispatcher(serverSocket, running, clientConnections, clientMessages):
    # Setting server socket to listen for up to 8 client connections
    serverSocket.listen(8)
    # Holds all dispatched threads for receiving messages from clients
    activeThreads = []
    
    while running.is_set():
        # Accept incoming client connections and store them in the clientConnections dictionary
        try:
            clientSocket, clientAddress = serverSocket.accept()
            print(f"Connection established with {clientAddress}")
            clientConnections[clientAddress] = clientSocket
        # Timer prevents this thread from blocking indefinitely
        except timeout:
            continue

        # Once a client is connected, dispatch a new thread to handle that client's incoming messages
        clientSocket.settimeout(1.0)
        serverRecievingThread = threading.Thread(target=receiveMessages, args=(clientSocket, clientAddress, running, clientMessages, clientConnections))
        serverRecievingThread.start()
        activeThreads.append(serverRecievingThread)

    print("Server is shutting down. Waiting for active threads to finish...")
    for thread in activeThreads:
        thread.join()
        print("Thread has been joined successfully.")