from socket import *

#set server
serverName = '127.0.0.1'
serverPort = 5500

#make UDP socket
clientSocket = socket(AF_INET, SOCK_DGRAM)

#User input
message = input('Enter your message:')

#send data to server with changing to byte string
clientSocket.sendto(message.encode(),(serverName, serverPort))

#recieve data from server(2048 byte)
reply, serverAddress = clientSocket.recvfrom(2048)

#show reply(change to string)
print(reply.decode())

#close socket
clientSocket.close()
