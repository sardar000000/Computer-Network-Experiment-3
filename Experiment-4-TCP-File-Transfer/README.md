# Experiment 4 - TCP File Transfer

A TCP client-server application that transfers a file from a client to a server. The client sends the filename length, filename, and file size, followed by the file contents in blocks. The server saves the file in `received_files/` and replies `File received successfully`.

## Files

- `tcp_server.py`: listens on port `5001`, receives files, and saves them in `received_files/`.
- `tcp_client.py`: asks for a file path, sends the file, and shows the server's reply.
- `sample.txt`: a 1,522-byte text file used for testing.
- `server_output.txt` and `client_output.txt`: output from the test run.
- `server_screenshot.png` and `client_screenshot.png`: renderings of that output.

## Run

Start the server in one terminal:

```bash
python tcp_server.py
```

In a second terminal, start the client and enter the full path of a file:

```bash
python tcp_client.py
```

For testing on one computer, the client connects to `127.0.0.1`. For two computers, change `SERVER_HOST` in `tcp_client.py` to the server's IPv4 address. Stop the server with `Ctrl+C`.

## Test results

| Test | Result |
|---|---|
| `sample.txt` (1,522 bytes) | Received; SHA-256 matches the original |
| 300,000-byte random binary file | Received across many 4 KB blocks; SHA-256 matches the original |
| Missing file | Client prints `File not found.` and sends nothing |

## Output screenshots

Client output:

![Experiment 4 client output](client_screenshot.png)

Server output:

![Experiment 4 server output](server_screenshot.png)
