# Terminal Chatroom

A Python terminal-based chatroom using socket programming for local network communication. Multiple users can send and receive messages in real time.

## Features
- Real-time messaging in terminal (no GUI)
- Multi-client support using threading
- Set usernames or nicknames
- Handles client disconnections gracefully
- Uses only Python built-in libraries (`socket`, `threading`)

## Files
- `server.py` — Handles client connections and broadcasts messages
- `client.py` — Connects to server, sends and receives messages
- `requirements.txt` — Project dependencies (Python built-in libraries)

## How to Run
1. Open a terminal and run the server:
```bash
python server.py
