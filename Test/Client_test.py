import socket
client=socket.socket()
client.connect(("127.0.0.1",5000))
client.send("Hello mr how is networking doing".encode())
print("message is delivered succesfully")
client.close()