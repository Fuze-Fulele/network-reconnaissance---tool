# Python Network Reconnaissance Tool

## Project Overview

A Python-based network reconnaissance and diagnostics tool that combines operating system utilities, subprocess execution and socket programming.

The application performs ping tests, concurrent TCP port scanning, basic HTTP response probing and scan report generation.

## Features

- IPv4 address validation
- Operating system detection
- Cross-platform ping execution
- Concurrent TCP port scanning
- Open port identification
- Basic HTTP HEAD response probing
- Automatic report generation
- Scan duration measurement

## Technologies

- Python 3
- Socket Programming
- Subprocess
- ThreadPoolExecutor
- OS Module
- IP Address Validation

## How to Run

Run the following command:

```bash
python network_recon.py
```

Enter an authorized target IPv4 address when prompted.

## Output

The application generates a text report inside the `results/` directory.

## Learning Objectives

This project demonstrates practical understanding of:

- TCP networking
- Socket programming
- Concurrent execution
- Operating system interaction
- Network diagnostics
- File handling and report generation

## Limitations

This tool performs basic network reconnaissance. It is not a vulnerability scanner and does not perform UDP scanning or comprehensive service identification.

## Disclaimer

For educational purposes and authorized network testing only. Only scan systems you own or have explicit permission to assess.
