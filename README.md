## Running the UDP Server

### 1. Start the Server
Open your first terminal and run the Python script:
```bash
python index.py
```

### 2. Connect with a Client
Open a second terminal to act as the client. Use netcat to connect via UDP:

```bash
# Replace <PORT> with your actual port number (e.g., 8080)
nc -u 127.0.0.1 <PORT>
```

### 3. Send a Message
Type your message in the client terminal and press Enter to send it to the server.
