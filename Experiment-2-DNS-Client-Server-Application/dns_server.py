#!/usr/bin/env python3
"""Experiment 2: DNS-based TCP client-server application (server)."""

import socket


HOST = '127.0.0.1'
PORT = 5000


def resolve(domain):
    if not domain:
        return 'Error: Domain name is empty.'
    try:
        addresses = socket.gethostbyname_ex(domain)[2]
    except socket.gaierror:
        return 'Error: Domain name could not be resolved.'
    if addresses:
        return 'IP Address(es): ' + ', '.join(addresses)
    return 'No IP address found.'


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind((HOST, PORT))
        server_socket.listen(5)
        print('DNS Server is running...', flush=True)
        print('Waiting for client connection...', flush=True)
        try:
            while True:
                client_socket, address = server_socket.accept()
                print('Connected to:', address, flush=True)
                with client_socket:
                    try:
                        domain = client_socket.recv(1024).decode('utf-8').strip()
                        print('Received domain:', domain, flush=True)
                        response = resolve(domain)
                    except UnicodeDecodeError:
                        response = 'Error: Invalid query received.'
                    client_socket.sendall(response.encode('utf-8'))
                    print('Response sent:', response, flush=True)
        except KeyboardInterrupt:
            pass


if __name__ == '__main__':
    main()
