#!/usr/bin/env python3
"""Read-only network diagnostics for Experiment 1 (Windows and Linux)."""

import argparse
import ipaddress
import os
from pathlib import Path
import platform
import re
import shutil
import socket
import subprocess


MAC_PATTERN = re.compile(r"\b(?:[0-9A-Fa-f]{2}[:-]){5}[0-9A-Fa-f]{2}\b")


def redact_mac(text, enabled):
    if enabled:
        return MAC_PATTERN.sub('<MAC redacted>', text)
    return text


def run(label, command, timeout, redact=False):
    print(f'\n[{label}]', flush=True)
    print('$ ' + ' '.join(command), flush=True)
    if not shutil.which(command[0]):
        print(f'Unavailable: {command[0]} is not installed.', flush=True)
        return None
    try:
        result = subprocess.run(command, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired as error:
        output = error.stdout or ''
        if isinstance(output, bytes):
            output = output.decode(errors='replace')
        if output.strip():
            print(redact_mac(output.strip(), redact), flush=True)
        print(f'Timed out after {timeout} seconds.', flush=True)
        return None
    except OSError as error:
        print(f'Could not run command: {error}', flush=True)
        return None
    output = (result.stdout or '').strip()
    errors = (result.stderr or '').strip()
    if output:
        print(redact_mac(output, redact), flush=True)
    if errors:
        print(redact_mac(errors, redact), flush=True)
    if not output and not errors:
        print('(no output)', flush=True)
    if result.returncode:
        print(f'Exit code: {result.returncode}', flush=True)
    return result


def valid_ipv4(value):
    try:
        return str(ipaddress.IPv4Address(value))
    except ipaddress.AddressValueError:
        return None


def windows_gateway(ipconfig_result):
    if ipconfig_result and ipconfig_result.stdout:
        match = re.search(r'Default Gateway[^\r\n]*?:\s*([0-9]{1,3}(?:\.[0-9]{1,3}){3})', ipconfig_result.stdout, re.I)
        if match:
            return valid_ipv4(match.group(1))
    return None


def linux_gateway(route_result):
    if route_result and route_result.stdout:
        match = re.search(r'^default\s+via\s+(\S+)', route_result.stdout, re.M)
        if match:
            return valid_ipv4(match.group(1))
    try:
        for line in Path('/proc/net/route').read_text().splitlines()[1:]:
            fields = line.split()
            if len(fields) >= 3 and fields[1] == '00000000':
                raw = bytes.fromhex(fields[2])
                return str(ipaddress.IPv4Address(raw[::-1]))
    except (OSError, ValueError):
        pass
    return None


def linux_interfaces(redact):
    print('\n[Network interfaces / MAC addresses]', flush=True)
    root = Path('/sys/class/net')
    if not root.exists():
        print('Unavailable: /sys/class/net is not present.', flush=True)
        return
    for interface in sorted(root.iterdir()):
        try:
            address = (interface / 'address').read_text().strip()
            state = (interface / 'operstate').read_text().strip()
        except OSError:
            continue
        print(f'{interface.name}: state={state}, MAC={redact_mac(address, redact)}', flush=True)


def dns_python():
    print('\n[DNS resolution through Python (IPv4)]', flush=True)
    try:
        addresses = sorted({entry[4][0] for entry in socket.getaddrinfo('google.com', None, socket.AF_INET)})
        print('google.com: ' + ', '.join(addresses), flush=True)
        return bool(addresses)
    except socket.gaierror as error:
        print(f'DNS lookup failed: {error}', flush=True)
        return False


def status(label, result):
    if result is None:
        return f'{label}: NOT RUN / UNAVAILABLE'
    return f'{label}: PASS' if result.returncode == 0 else f'{label}: FAIL (exit {result.returncode})'


def main():
    parser = argparse.ArgumentParser(description='Run read-only network diagnostics for Experiment 1.')
    parser.add_argument('--gateway', help='Override the detected default gateway IPv4 address.')
    parser.add_argument('--timeout', type=int, default=15, help='Timeout per command in seconds (default: 15).')
    parser.add_argument('--redact-mac', action='store_true', help='Hide MAC addresses in the output.')
    args = parser.parse_args()
    if args.timeout <= 0:
        parser.error('--timeout must be greater than zero')
    if args.gateway and not valid_ipv4(args.gateway):
        parser.error('--gateway must be a valid IPv4 address')

    system = platform.system()
    print('EXPERIMENT 1 - IDENTIFICATION OF NETWORK HARDWARE AND NETWORK TROUBLESHOOTING', flush=True)
    print(f'Operating system: {system}', flush=True)
    print('Physical switch, router and cable identification must be done manually; this script inspects software-visible network interfaces.', flush=True)

    if os.name == 'nt':
        ipconfig = run('Basic IP configuration', ['ipconfig'], args.timeout, args.redact_mac)
        run('Detailed IP configuration', ['ipconfig', '/all'], args.timeout, args.redact_mac)
        run('MAC addresses', ['getmac'], args.timeout, args.redact_mac)
        gateway = args.gateway or windows_gateway(ipconfig)
        ping = lambda host: ['ping', '-n', '4', host]
        dns_command = ['nslookup', 'google.com']
        trace_command = ['tracert', 'google.com']
    else:
        run('Network interfaces and IP addresses', ['ip', '-brief', 'address'], args.timeout)
        route = run('Routing table', ['ip', 'route'], args.timeout)
        linux_interfaces(args.redact_mac)
        gateway = args.gateway or linux_gateway(route)
        ping = lambda host: ['ping', '-c', '4', '-W', '1', host]
        dns_command = ['nslookup', 'google.com'] if shutil.which('nslookup') else ['getent', 'ahostsv4', 'google.com']
        trace_command = ['traceroute', '-n', '-m', '15', 'google.com'] if shutil.which('traceroute') else ['tracepath', '-n', 'google.com'] if shutil.which('tracepath') else None

    loopback = run('Loopback / local TCP-IP stack', ping('127.0.0.1'), args.timeout)
    if gateway:
        print(f'\nDetected default gateway: {gateway}', flush=True)
        gateway_result = run('Default gateway reachability', ping(gateway), args.timeout)
    else:
        print('\nDefault gateway: not detected; pass --gateway <IPv4> to test it.', flush=True)
        gateway_result = None
    external = run('External IPv4 reachability', ping('8.8.8.8'), args.timeout)
    dns_command_result = run('DNS name resolution', dns_command, args.timeout)
    dns_python_ok = dns_python()
    if trace_command:
        trace = run('Route to google.com', trace_command, args.timeout)
    else:
        print('\n[Route to google.com]', flush=True)
        print('Unavailable: traceroute/tracepath is not installed. Windows equivalent: tracert google.com', flush=True)
        trace = None
    if os.name != 'nt':
        run('Local routing decision for 8.8.8.8', ['ip', 'route', 'get', '8.8.8.8'], args.timeout)

    print('\n[Summary]', flush=True)
    print(status('Loopback', loopback), flush=True)
    print(status('Default gateway', gateway_result), flush=True)
    print(status('External IPv4', external), flush=True)
    print('DNS: PASS' if dns_python_ok or (dns_command_result and dns_command_result.returncode == 0) else 'DNS: FAIL', flush=True)
    print(status('Traceroute', trace), flush=True)
    print('ICMP may be filtered by a firewall even when Internet access works.', flush=True)


if __name__ == '__main__':
    main()
