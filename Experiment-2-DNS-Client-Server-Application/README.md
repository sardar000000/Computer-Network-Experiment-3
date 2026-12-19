# Experiment 2 - DNS Client-Server Application

A TCP client sends a domain name to a server on `127.0.0.1:5000`. The server resolves the name to IPv4 address(es) and returns the result, or an error message if resolution fails.

## Files

- `dns_server.py`: TCP server that accepts one domain name per connection and replies with its IPv4 address(es).
- `dns_client.py`: TCP client. Takes the domain as an argument, or prompts for it.
- `server_output.txt`: server log from the test run.
- `client_output.txt`: client transcript from the test run.

## Run

Start the server in one terminal:

```bash
python3 dns_server.py
```

In a second terminal, query a domain:

```bash
python3 dns_client.py google.com
```

Or run `python3 dns_client.py` and type the domain when prompted. Stop the server with `Ctrl+C`.

## Test results

| Query | Result |
|---|---|
| `google.com` | Returned six IPv4 addresses |
| `localhost` | Returned `127.0.0.1` |
| `nonexistent.invalid` | `Error: Domain name could not be resolved.` |

The exact addresses returned for `google.com` depend on the DNS server and may differ on other runs.

## Output screenshots

Client output:

![Experiment 2 client output](client_screenshot.png)

Server output:

![Experiment 2 server output](server_screenshot.png)

The images are renderings of the captured text in `client_output.txt` and `server_output.txt`.
