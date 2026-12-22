from socket import *

serverName='servername'
serverPort=12000

serverSocket = socket(AF_INET,SOCK_STREAM);
serverSocket.bind('',serverPort)

serverSocket.listen(1)
print ('The server is ready to receive');

while True:
    connectionSocket,addr=serverSocket.accept()
    sentence=connectionSocket.recv(1024).decode();
    capitalizedSentecne=sentence.upper()
    connectionSocket.send(capitalizedSentecne.encode())
    connectionSocket.close();


