import socket
import threading

# Define the host and port for the server
HOST = 'localhost'
PORT = 12345

# Function to receive messages from the server
def receive_messages(client_socket):
    """
    Continuously listens for incoming messages from the server and prints them.
    """
    while True:
        try:
            # Receive message from server
            message = client_socket.recv(1024).decode('utf-8')
            if not message:
                break
            print(message)
        except:
            # Handle disconnection or errors
            print("Disconnected from server.")
            break

# Function to send messages to the server
def send_messages(client_socket, username):
    """
    Allows the user to input messages and sends them to the server.
    """
    while True:
        try:
            # Get user input
            message = input()
            if message.lower() == 'quit':
                # Send a quit message or just close
                client_socket.close()
                break
            # Send the message
            client_socket.send(message.encode('utf-8'))
        except:
            # Handle errors (e.g., connection lost)
            print("Error sending message. Disconnecting.")
            break

# Main client function
def main():
    """
    Connects to the server, prompts for username, and starts threads for sending and receiving.
    """
    # Create a socket object
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        # Connect to the server
        client_socket.connect((HOST, PORT))
        print("Connected to the server.")

        # Prompt for username
        username = input("Enter your username: ")
        # Send username to server
        client_socket.send(username.encode('utf-8'))

        # Start a thread to receive messages
        receive_thread = threading.Thread(target=receive_messages, args=(client_socket,))
        receive_thread.start()

        # Start sending messages in the main thread
        send_messages(client_socket, username)

    except ConnectionRefusedError:
        print("Unable to connect to the server. Make sure the server is running.")
    except KeyboardInterrupt:
        print("Client shutting down.")
    finally:
        # Close the socket
        client_socket.close()

if __name__ == "__main__":
    main()
