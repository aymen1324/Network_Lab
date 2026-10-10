# Import Python's networking module.
import socket

# Create a TCP socket.
server = socket.socket()

# Our phone number:
# 127.0.0.1 means "this device" (called localhost).
# 5000 is the port we'll use.
server.bind(("127.0.0.1", 5000))

print("Server is ready brother .")

# Tell the operating system:
# "I'm ready to accept incoming connections."
server.listen()

print("Waiting for a you...")

# Pause here until a client connects.
client, address = server.accept()

print(f"Client connected from {address}")

# Receive up to 1024 bytes.
message = client.recv(1024)

# Convert bytes into readable text.
print("Message:", message.decode())

# Clean up.
client.close()
server.close()