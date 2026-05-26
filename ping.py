import subprocess
import time


def ping_host(host):
    start = time.time()

    result = subprocess.run(
        ["ping", "-c", "1", host],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    end = time.time()

    latency = round((end - start) * 1000, 2)

    if result.returncode == 0:
        print(f"Host: {host}")
        print("Status: Online")
        print(f"Latency: {latency}ms")
    else:
        print(f"Host: {host}")
        print("Status: Offline")


if __name__ == "__main__":
    target = input("Enter IP address: ")
    ping_host(target)
