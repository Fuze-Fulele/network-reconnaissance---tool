
import socket
import subprocess
import os
import ipaddress
import platform
import time

from datetime import datetime
from concurrent.futures import ThreadPoolExecutor


# 1. OPERATING SYSTEM SETUP


os.system("cls" if os.name == "nt" else "clear")

print("=" * 50)
print("       🔒 PYTHON NETWORK RECONNAISSANCE TOOL")
print("=" * 50)

print(f"[*] Operating System: {platform.system()}")
print(f"[*] Current Folder: {os.getcwd()}")



# 2. TARGET VALIDATION


target = input("\n[*] Enter target IPv4 address: ").strip()

try:
    ipaddress.IPv4Address(target)
except ipaddress.AddressValueError:
    print("[!] Invalid IPv4 address. Exiting.")
    raise SystemExit(1)



#RESULTS DIRECTORY


results_folder = "results"
os.makedirs(results_folder, exist_ok=True)

print(f"[*] Results directory: {results_folder}/")



# PING USING SUBPROCESS


report = []

scan_start = time.perf_counter()
scan_time = datetime.now().astimezone()

report.append("NETWORK RECONNAISSANCE REPORT")
report.append("=" * 50)
report.append(f"Target IP: {target}")
report.append(f"Operating System: {platform.system()}")
report.append(f"Scan Date: {scan_time.isoformat()}")

print("\n[1] SUBPROCESS - PING TEST")

flag = "-n" if os.name == "nt" else "-c"

try:
    ping_result = subprocess.run(
        ["ping", flag, "2", target],
        capture_output=True,
        text=True,
        timeout=10,
        check=False
    )

    print(ping_result.stdout)

    if ping_result.stderr:
        print(ping_result.stderr)

    ping_status = (
        "REACHABLE" if ping_result.returncode == 0
        else "NO PING RESPONSE"
    )

    report.append("\nPING RESULT:")
    report.append(ping_status)
    report.append(ping_result.stdout)

except subprocess.TimeoutExpired:
    ping_status = "PING TIMED OUT"
    print("[!] Ping operation timed out.")
    report.append(ping_status)

except OSError as error:
    ping_status = "PING ERROR"
    print(f"[!] Ping error: {error}")
    report.append(str(error))


# TCP PORT SCANNING

print("\n[2] SOCKET - TCP PORT SCANNING")

def scan(port):
    try:
        with socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        ) as s:

            s.settimeout(0.5)

            connection = s.connect_ex((target, port))

            if connection == 0:

                try:
                    service = socket.getservbyport(
                        port, "tcp"
                    )
                except OSError:
                    service = "Unknown service"

                return (port, service)

    except OSError:
        return None

    return None


ports = range(1, 1025)
open_ports = []

with ThreadPoolExecutor(max_workers=100) as executor:

    results = executor.map(scan, ports)

    for result in results:

        if result is not None:
            open_ports.append(result)

            port, service = result

            print(
                f"[+] Port {port} OPEN - {service}"
            )


report.append("\nOPEN TCP PORTS:")

if open_ports:
    for port, service in open_ports:
        report.append(
            f"Port {port} - {service}"
        )
else:
    report.append("No open TCP ports discovered.")


# HTTP RESPONSE PROBE

print("\n[3] SOCKET - HTTP RESPONSE PROBE")

http_response = "HTTP probe not performed."

if any(port == 80 for port, service in open_ports):

    try:
        with socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        ) as s:

            s.settimeout(3)

            s.connect((target, 80))

            request = (
                f"HEAD / HTTP/1.1\r\n"
                f"Host: {target}\r\n"
                f"Connection: close\r\n"
                f"\r\n"
            )

            s.sendall(request.encode("ascii"))

            response = s.recv(1024).decode(
                "utf-8", errors="replace"
            )

            http_response = response or (
                "Server returned an empty response."
            )

            print("[+] HTTP Response:")
            print(http_response[:500])

    except socket.timeout:
        http_response = "HTTP response timed out."
        print("[!] HTTP response timed out.")

    except OSError as error:
        http_response = f"HTTP error: {error}"
        print(f"[!] HTTP error: {error}")

else:
    print("[!] Port 80 is not open. HTTP probe skipped.")

report.append("\nHTTP RESPONSE:")
report.append(http_response)


# ==========================================
# 7. SAVE SCAN REPORT
# ==========================================

scan_duration = time.perf_counter() - scan_start

report.append("\nSCAN SUMMARY:")
report.append(f"Open ports found: {len(open_ports)}")
report.append(f"Ping status: {ping_status}")
report.append(f"Scan duration: {scan_duration:.2f} seconds")

report_path = os.path.join(
    results_folder,
    "scan_report.txt"
)

try:
    with open(
        report_path,
        "w",
        encoding="utf-8"
    ) as file:

        file.write("\n".join(report))

    print("\n" + "=" * 50)
    print("[+] SCAN COMPLETE!")
    print(f"[+] Open ports: {len(open_ports)}")
    print(f"[+] Duration: {scan_duration:.2f} seconds")
    print(f"[+] Report saved: {report_path}")
    print("=" * 50)

except OSError as error:
    print(f"[!] Could not save report: {error}")
