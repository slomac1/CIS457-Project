========================================================================
CIS 457 - Data Communications Project Part 3
========================================================================

GENERAL INFORMATION
-------------------
* Date 11/30/2026
* Group Members: Chase Sloma, Dominik Pathuis
* Github Repository Link: https://github.com/slomac1/CIS457-Project

PROJECT DESCRIPTION
-------------------
A single server tranfers group messages for up to 8 users utilizing
TCP socket connections. The server does not input or output any
messages within its terminal, it is only meant to recieve and send out 
messages between all clients attached. 

HOW TO RUN
----------
1. Dowload the zip file onto all devices within the same network that will
   be utilizing the server or client programs.
2. Extract the file into a folder location.
3. Open a terminal on the device to be used as the server and type in
   command 'ipconfig' to find that devices IP address. Note address for later
4. Navigate to the folder containing the extracted files and launch the server
   with command 'python server.py'
5. Once server is running, navigate to the extracted folder on all devices
   being used as clients.
6. Launch each client using command 'python client.py'
7. Once launched client user will be prompted to type in server IP address.
8. After address is inputed client will be connected to server and can
   communicate with any other clients attached to same server.
9. When finished, type 'exit' into client to exit program, or Ctrl+C on the
   server to forcibly close the connection to all clients. 