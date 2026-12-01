from socket import *
import threading
from threadSocketWorker import receiveMessages

def threadSocketDispatcher(serverSocket, running, clientConnections, clientMessages):
    serverSocket.listen(8)
    activeThreads = []
    while running.is_set():
        try:
            clientSocket, clientAddress = serverSocket.accept()
            print(f"Connection established with {clientAddress}")
            clientConnections[clientAddress] = clientSocket
        except timeout:
            continue

        # Thread worker for receiving messages from the client
        clientSocket.settimeout(1.0)  # Set a timeout for the socket to prevent blocking
        serverRecievingThread = threading.Thread(target=receiveMessages, args=(clientSocket, clientAddress, running, clientMessages, clientConnections))
        serverRecievingThread.start()
        activeThreads.append(serverRecievingThread)

    print("Server is shutting down. Waiting for active threads to finish...")
    for thread in activeThreads:
        thread.join()
        print("Thread has been joined successfully.")