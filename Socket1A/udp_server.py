from socket import *

#set port number
serverPort = 5500

#make UDP socket
serverSocket = socket(AF_INET, SOCK_DGRAM)

#bind port and socket
serverSocket.bind(('', serverPort))

print('The server is ready to receive')

#start to receive data
while True:
    #receive message from client
    message, clientAddress = serverSocket.recvfrom(2048)
    
    #change byte string message from string
    reply = message.decode().upper()
    
    #reply to client
    serverSocket.sendto(reply.encode(), clientAddress)