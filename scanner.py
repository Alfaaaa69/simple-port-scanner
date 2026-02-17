import socket
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime

COMMON_PORTS = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    3306: "MySQL",
    8080: "HTTP-Proxy"
}

open_ports = []

def banner():
    print("=" * 50)
    print("        SIMPLE PORT SCANNER v1.0")
    print("        Made By Alfaaa")
    print("=" * 50)


def scan(target, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)

        if sock.connect_ex((target, port)) == 0:
            service = COMMON_PORTS.get(port, "Unknown")
            print(f"[OPEN] {port:<6} | {service}")
            open_ports.append(port)

        sock.close()
    except:
        pass


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Simple Multi-threaded Port Scanner")
    parser.add_argument("-t", "--target", required=True, help="Target IP or domain")
    parser.add_argument("-p", "--ports", required=True, help="Port range (contoh: 1-1000)")

    args = parser.parse_args()

    target = args.target
    start_port, end_port = map(int, args.ports.split("-"))

    banner()
    print(f"Target      : {target}")
    print(f"Port Range  : {start_port}-{end_port}")
    print(f"Start Time  : {datetime.now()}")
    print("-" * 50)

    with ThreadPoolExecutor(max_workers=100) as executor:
        for port in range(start_port, end_port + 1):
            executor.submit(scan, target, port)

    print("-" * 50)
    print(f"Scan Done. Total open ports: {len(open_ports)}")
