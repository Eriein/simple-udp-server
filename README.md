## Running the UDP Server
Start the Server Open your first terminal and run the Python script:

python index.py
Connect with a Client Open a second terminal to act as the client. Use netcat to connect via UDP:

# Replace <PORT> with your actual port (e.g., 8080)
nc -u 127.0.0.1 <PORT>
Send a Message Type your message in the second terminal and hit Enter to send it to the server.
