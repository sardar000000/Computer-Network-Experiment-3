# Computer Network Lab

Computer Networks Laboratory experiments in Python.

## Experiments

| No. | Experiment | Folder |
|---|---|---|
| 1 | Identification of Network Hardware and Network Troubleshooting | [Experiment-1-Network-Hardware-and-Troubleshooting](Experiment-1-Network-Hardware-and-Troubleshooting/) (output and screenshot inside) |
| 2 | DNS Client-Server Application | [Experiment-2-DNS-Client-Server-Application](Experiment-2-DNS-Client-Server-Application/) (output and screenshots inside) |
| 3 | UDP Client-Server Communication (this folder's root files) | `udp_server.py`, `udp_client.py` in this folder |

## Experiment 3 - UDP Client-Server Communication

A Python UDP client-server application. The client sends messages to a server on `127.0.0.1:12345`; the server prints each message and replies with `Message received by UDP Server`.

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
