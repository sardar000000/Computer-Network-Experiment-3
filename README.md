# Computer Network - Experiment 3

A Python UDP client-server application for the Computer Networks Laboratory. The client sends messages to a server on `127.0.0.1:12345`; the server prints each message and replies with `Message received by UDP Server`.

## Requirements

- Python 3
- No third-party packages

## Run

Open two terminals in this directory. Start the server first:

```bash
python udp_server.py
```

In the second terminal, start the client:

```bash
python udp_client.py
```

Use `python3` instead of `python` if that is how Python 3 is installed on your system.

Enter messages such as:

```text
Hello Server
Player 1 moved to position 10, 20
exit
```

`exit` closes the client without sending a datagram. Stop the server with `Ctrl+C`.

## Output screenshot

![Experiment 3 UDP server and client output](output_screenshot.png)

## Files

- `udp_server.py`: binds a UDP socket and replies to each datagram.
- `udp_client.py`: sends user-entered messages and displays server replies.
- `output.txt`: captured output from a successful local run. The client port is assigned by the operating system and may differ on another run.
- `output_screenshot.png`: screenshot of the verified server and client output.

UDP is connectionless: this example does not implement delivery guarantees, retransmission, or message ordering.
