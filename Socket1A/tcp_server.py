from socket import *

#set port number
serverPort = 12000

#make TCP socket
serverSocket = socket(AF_INET, SOCK_STREAM)

#bind IP address and port
serverSocket.bind(('', serverPort))

#start receiving
serverSocket.listen(1)

print('The server is ready to receive')

while True:
    #accept client to connect(make new socket)
    connectionSocket, addr = serverSocket.accept()
    
    try:
        #get message and decode
        message = connectionSocket.recv(1024).decode()
        #capitalize the message
        reply = message.upper()
        #encode and send message
        connectionSocket.send(reply.encode())
        
    finally:
        #close socket
        connectionSocket.close()