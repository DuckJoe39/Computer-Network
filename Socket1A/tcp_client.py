from socket import *

#set server name and port number
serverName = '127.0.0.1' 
serverPort = 12000

#make TCP socket
clientSocket = socket(AF_INET, SOCK_STREAM)

#connect to server
clientSocket.connect((serverName, serverPort))

#User input
massage = input('Enter message: ')

#send to server
clientSocket.send(massage.encode())

#receive from server
reply = clientSocket.recv(1024)

#show reply
print(reply.decode())

#close socket
clientSocket.close()
