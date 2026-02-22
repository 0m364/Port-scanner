import socket
import threading
import ssl
from vulnerability_data import VULNERABILITY_DATA

print_lock = threading.Lock()

def grab_banner(target, port):
    try:
        s = socket.socket()
        s.settimeout(2)
        if port == 443:
            context = ssl.create_default_context()
            context.check_hostname = False
            context.verify_mode = ssl.CERT_NONE
            s = context.wrap_socket(s, server_hostname=target)

        s.connect((target, port))

        if port in [80, 443, 8080]:
            s.send(b'HEAD / HTTP/1.0\r\n\r\n')

        banner = s.recv(1024).decode('utf-8', errors='ignore').strip()
        s.close()
        return banner
    except:
        return "Unknown/No Banner"

def port_scan(target, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((target, port))
        sock.close()
        return result == 0
    except Exception as e:
        print(f"An error occurred: {e}")
        return False

def scan_range(target, start_port, end_port):
    for port in range(start_port, end_port):
        if port_scan(target, port):
            banner = grab_banner(target, port)
            vuln_info = VULNERABILITY_DATA.get(port)

            with print_lock:
                print(f"\n[+] Port {port} is OPEN")
                print(f"    Banner: {banner}")

                if vuln_info:
                    print(f"    Service: {vuln_info['service']} ({vuln_info['description']})")
                    print(f"    Vulnerability Assessment:")
                    print(f"      {vuln_info['assessment']}")
                    print(f"    Potential Attack Vectors:")
                    for attack in vuln_info['attacks']:
                        print(f"      - {attack}")
                else:
                    print("    Service: Unknown")
                    print("    Assessment: No specific vulnerability data available.")
                    print("    Recommendation: Perform manual banner analysis.")
                print("-" * 40)

def main():
    target = input("Enter the target IP address: ")
    start_port = int(input("Enter the starting port number: "))
    end_port = int(input("Enter the ending port number: "))

    print(f"\nScanning {target} from port {start_port} to {end_port}...\n")

    threads = []
    for i in range(start_port, end_port+1, 100):
        end = min(i+100, end_port+1)
        thread = threading.Thread(target=scan_range, args=(target, i, end))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    print("Scanning complete.")

if __name__ == '__main__':
    main()
