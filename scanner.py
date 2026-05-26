import os

if os.geteuid() != 0:
    print("Please run this script with sudo.")
    exit()

from scapy.all import ARP, Ether, srp
from rich.console import Console
from rich.table import Table
import socket

console = Console()


def scan_network(ip_range):
    arp = ARP(pdst=ip_range)
    ether = Ether(dst="ff:ff:ff:ff:ff:ff")

    packet = ether / arp

    result = srp(packet, timeout=2, verbose=0)[0]

    devices = []

    for sent, received in result:
        ip = received.psrc

        try:
            hostname = socket.gethostbyaddr(ip)[0]
        except socket.herror:
            hostname = "Unknown"

        devices.append({
            "ip": ip,
            "mac": received.hwsrc,
            "hostname": hostname
        })

    return devices


def display_devices(devices):
    table = Table(title="Active Network Devices")

    table.add_column("IP Address", style="cyan")
    table.add_column("MAC Address", style="green")
    table.add_column("Hostname", style="magenta")

    for device in devices:
        table.add_row(
            device["ip"],
            device["mac"],
            device["hostname"]
        )

    console.print(table)


if __name__ == "__main__":
    ip_range = "192.168.1.0/24"

    console.print(f"[bold yellow]Scanning network:[/bold yellow] {ip_range}")

    devices = scan_network(ip_range)

    display_devices(devices)
