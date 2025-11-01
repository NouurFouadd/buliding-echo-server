import socket

# 1️⃣ Set up the server address and port
HOST = '127.0.0.1'  # Must match the server's IP
PORT = 65433      # Must match the server's port

# 2️⃣ Create the client socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 3️⃣ Connect to the server
client_socket.connect((HOST, PORT))

print("Connected to the server. You can now send messages!")
print("Examples:")
print("  Ahello  → descending order")
print("  Cpython → ascending order")
print("  Dapple  → capitalize letters")
print("  Xtest   → echo same message")
print("Type 'exit' to close the connection.\n")

# 4️⃣ Send and receive messages
while True:
    message = input("Enter message: ")

    if message.lower() == 'exit':
        break

    # Send message to the server
    client_socket.sendall(message.encode())

    # Receive reply from the server
    data = client_socket.recv(1024).decode()
    print(f"Server reply: {data}")

# 5️⃣ Close the connection
client_socket.close()
