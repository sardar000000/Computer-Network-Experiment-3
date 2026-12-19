# Experiment 1 - Identification of Network Hardware and Network Troubleshooting

This experiment identifies network hardware and tests connectivity using standard operating-system tools.

## Files

- `network_diagnostics.py`: cross-platform, read-only diagnostic script (Windows, Linux). It shows IP configuration, MAC addresses, the default gateway, and runs loopback, gateway, external IPv4, DNS, and route tests.
- `network_commands.bat`: Windows batch file with the same checks, using `ipconfig`, `getmac`, `ping`, `nslookup`, and `tracert`. It pauses at the end and asks for the default gateway.
- `output.txt`: captured output of `network_diagnostics.py` from a Linux sandbox run.

## Run

Windows (Command Prompt, in this folder):

```bat
network_commands.bat
```

Any OS with Python 3:

```bash
python3 network_diagnostics.py --timeout 10
```

Options: `--gateway <IPv4>` overrides the detected gateway, `--redact-mac` hides MAC addresses, and `--timeout <seconds>` sets the timeout per command.

## Notes on the captured output

The captured run was made in a restricted Linux sandbox that does not allow raw ICMP sockets. As a result, `ping` failed with `Operation not permitted`, so the loopback, gateway, and external IPv4 checks show `FAIL` even though the stack is working. DNS resolution (`google.com`) succeeded, and the script reported `DNS: PASS`. On a normal machine, the ping tests should pass when the network is reachable. Some networks also block ICMP, so a ping failure does not always mean the Internet is down.

Physical hardware identification (switch, router, cable, NIC type) must be done by inspection; the scripts only see software-visible interfaces.

## Output screenshot

![Experiment 1 output](output_screenshot.png)

The image is a rendering of the captured text in `output.txt`.
