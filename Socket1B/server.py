#Programming Assignment 1B: Web Server

#import socket module
from socket import *
serverSocket = socket(AF_INET, SOCK_STREAM)
#Prepare a sever socket

#### Fill in start ####
serverPort = 6789
serverSocket.bind(('', serverPort))
serverSocket.listen(1)
#### Fill in end ####

while True:
    #Establish the connection
    print ('Ready to serve...')
    connectionSocket, addr = serverSocket.accept()#### Fill in here ####

    try:
        message = connectionSocket.recv(1024).decode()#### Fill in here ####
        filename = message.split()[1]
        f = open(filename[1:])
        outputdata = f.read()#### Fill in here ####
        print (outputdata)

        #Send one HTTP header line into socket

	#### Fill in start ####
        header = "HTTP/1.1 200 OK\r\n"
        header += "Connection: close"
        header += "Content-Type: text/html\r\n"
        header += "\r\n"
        connectionSocket.send(header.encode())
	#### Fill in end ####

        #Send the content of the requested file to the client
        for i in range(0, len(outputdata)):
            connectionSocket.send(outputdata[i].encode())
        connectionSocket.close()

    except IOError:
        #Send response message for file not found
	#### Fill in start ####
        print("404 Not Found")
        header = "HTTP/1.1 404 Not Found\r\n"
        header += "Content-Type: text/html\r\n"
        header += "\r\n"
        connectionSocket.send(header.encode())
	#### Fill in end #### 
       
        #Close client socket
	#### Fill in start ####
    finally:
        connectionSocket.close()
	#### Fill in end ####

serverSocket.close()