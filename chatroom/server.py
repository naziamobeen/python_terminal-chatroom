import socket
import threading

# Define the host and port for the server
HOST = 'localhost'
PORT = 12345

# List to keep track of connected clients and their usernames
clients = []
usernames = []

# Function to broadcast messages to all connected clients
def broadcast(message, client_socket=None):
    """
    Sends a message to all clients except the sender (if specified).
    """
    for client in clients:
        if client != client_socket:
            try:
                client.send(message.encode('utf-8'))
            except:
                # If sending fails, remove the client
                remove_client(client)

# Function to remove a client from the list
def remove_client(client_socket):
    """
    Removes a client from the clients list and closes the connection.
    """
    if client_socket in clients:
        index = clients.index(client_socket)
        username = usernames[index]
        clients.remove(client_socket)
        usernames.remove(username)
        client_socket.close()
        # Broadcast that the user has left
        broadcast(f"{username} has left the chat.")

# Function to handle individual client connections
def handle_client(client_socket):
    """
    Handles communication with a single client.
    Receives username, broadcasts join message, then listens for messages.
    """
    try:
        # Receive username from client
        username = client_socket.recv(1024).decode('utf-8')
        usernames.append(username)
        clients.append(client_socket)

        # Broadcast that a new user has joined
        broadcast(f"{username} has joined the chat.")

        while True:
            # Receive message from client
            message = client_socket.recv(1024).decode('utf-8')
            if not message:
                break
            # Broadcast the message with username
            broadcast(f"{username}: {message}", client_socket)
    except:
        # Handle any exceptions (e.g., client disconnects abruptly)
        pass
    finally:
        # Remove client when done
        remove_client(client_socket)

# Main server function
def main():
    """
    Sets up the server socket, listens for connections, and starts threads for clients.
    """
    # Create a socket object
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        # Bind the socket to the host and port
        server_socket.bind((HOST, PORT))
        # Listen for incoming connections
        server_socket.listen()
        print(f"Server is listening on {HOST}:{PORT}")

        while True:
            # Accept a new connection
            client_socket, client_address = server_socket.accept()
            print(f"New connection from {client_address}")

            # Start a new thread to handle the client
            thread = threading.Thread(target=handle_client, args=(client_socket,))
            thread.start()
    except KeyboardInterrupt:
        print("Server shutting down.")
    finally:
        # Close the server socket
        server_socket.close()

if __name__ == "__main__":
    main()
