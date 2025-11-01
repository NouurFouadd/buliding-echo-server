import socket

# 1️⃣ Set up the server
HOST = '127.0.0.1'   # Localhost (server address)
PORT = 65433

# 2️⃣ Create the server socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 3️⃣ Bind the socket to the address and port
server_socket.bind((HOST, PORT))

# 4️⃣ Start listening for client connections
server_socket.listen()
print(f"Server is listening on {HOST}:{PORT}...")

# 5️⃣ Accept a client connection
conn, addr = server_socket.accept()
print(f"Connected by {addr}")

# 6️⃣ Keep receiving data from the client
while True:
    data = conn.recv(1024).decode()  # Receive data and decode it
    if not data:
        break  # Stop if no data received

    print(f"Received from client: {data}")

    # 7️⃣ The first character decides the operation
    order_type = data[0].upper()  # Get first character as uppercase
    text = data[1:]               # The rest of the string

    # 8️⃣ Apply the correct operation
    if order_type == 'A':  # Descending
        sorted_text = ''.join(sorted(text, reverse=True))
    elif order_type == 'C':  # Ascending
        sorted_text = ''.join(sorted(text))
    elif order_type == 'D':  # Capitalize
        sorted_text = text.upper()
    else:  # Echo back the same message
        sorted_text = data

    # 9️⃣ Send the result back to the client
    conn.sendall(sorted_text.encode())

# 🔟 Close the connection
conn.close()
server_socket.close()
