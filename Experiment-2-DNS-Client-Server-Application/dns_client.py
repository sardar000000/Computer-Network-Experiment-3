#!/usr/bin/env python3
"""Experiment 2: DNS-based TCP client-server application (client)."""

import argparse
import socket


HOST = '127.0.0.1'
PORT = 5000


def main():
    parser = argparse.ArgumentParser(description='Send a domain-name query to the DNS server.')
    parser.add_argument('domain', nargs='?', help='Optional domain name; otherwise the client prompts for it.')
    args = parser.parse_args()

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        client_socket.settimeout(10)
        try:
            client_socket.connect((HOST, PORT))
            domain = args.domain.strip() if args.domain is not None else input('Enter domain name: ').strip()
            client_socket.sendall(domain.encode('utf-8'))
            chunks = []
            while True:
                chunk = client_socket.recv(4096)
                if not chunk:
                    break
                chunks.append(chunk)
            response = b''.join(chunks).decode('utf-8')
            print('\nDNS Resolution Result:')
            print(response)
        except ConnectionRefusedError:
            print('Error: DNS server is not running.')
        except (OSError, UnicodeDecodeError) as error:
            print('Network error:', error)


if __name__ == '__main__':
    main()
