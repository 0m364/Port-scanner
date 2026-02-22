# Red Team Port Scanner

A Python-based port scanner designed for red team assessments and security auditing. This tool scans a target IP range for open ports, attempts to grab service banners, and provides a vulnerability assessment based on common service configurations.

## Features

- **Port Scanning**: Identifies open TCP ports on a target system.
- **Banner Grabbing**: Retrieves service banners to identify running software versions.
- **Vulnerability Assessment**: Maps open ports to known potential vulnerabilities and common attack vectors.
- **Report Generation**: Outputs a detailed report for each open port, including service description and recommended security tests.

## Usage

1.  Run the script:
    ```bash
    python RedTeamScanner.py
    ```
2.  Enter the target IP address.
3.  Enter the starting and ending port numbers.

## Disclaimer

**EDUCATIONAL AND AUTHORIZED USE ONLY**

This tool is intended for educational purposes and authorized security testing only. Using this tool to scan targets without explicit permission is illegal and unethical. The authors are not responsible for any misuse of this software.

The "Potential Attack Vectors" listed in the output are for informational purposes to help security professionals understand the risks associated with exposed services. They should only be tested in a controlled environment with proper authorization.
