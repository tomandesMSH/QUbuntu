import subprocess
import webbrowser
import sys
import socket
import os

try:
    import yaml
except ImportError:
    print("Missing dependency: pyyaml. Installing it now...")
    subprocess.run([sys.executable, "-m", "pip", "install", "pyyaml"], check=True)
    import yaml

# copy config.yaml to config.local.yaml and edit it before running⚠️️

_HERE = os.path.dirname(os.path.abspath(__file__))
# config.local.yaml (gitignored) takes precedence over the committed template
CONFIG_PATH = os.path.join(_HERE, "config.local.yaml")
if not os.path.exists(CONFIG_PATH):
    CONFIG_PATH = os.path.join(_HERE, "config.yaml")

with open(CONFIG_PATH, "r") as f:
    config = yaml.safe_load(f)

SSH_USER = config["ssh_user"]
SSH_IP = config["ssh_ip"]
SERVER_MAC = config["server_mac"]
BROADCAST_IP = config["broadcast_ip"]  # Broadcast address ONLY used for WOL

CASAOS_URL = f"http://{SSH_IP}:{config['casaos_port']}"
JELLYFIN_URL = f"http://{SSH_IP}:{config['jellyfin_port']}"
ROUTER_URL = config["router_url"]


def connect_ssh():
    print(f"Connecting to {SSH_USER}@{SSH_IP} via SSH...\n")
    try:
        subprocess.run(["ssh", f"{SSH_USER}@{SSH_IP}"])
    except FileNotFoundError:
        print("Error: 'ssh' command not found. Make sure OpenSSH client is installed.")
    except KeyboardInterrupt:
        print("SSH session interrupted.")


def open_url(url, name):
    print(f"Opening {name} at {url} ...")
    webbrowser.open(url)


def server_boot():
    print(f"Sending Magic Packet to {SERVER_MAC} via {BROADCAST_IP}...")
    try:
        # Build raw magic packet payload
        mac_bytes = bytes.fromhex(SERVER_MAC.replace(":", "").replace("-", ""))
        magic_packet = b'\xff' * 6 + mac_bytes * 16

        # Send packet over UDP broadcast
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
            sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
            sock.sendto(magic_packet, (BROADCAST_IP, 9))

        print("Magic Packet sent successfully!")
    except Exception as e:
        print(f"Error sending Magic Packet: {e}")


def server_power_off():
    print(f"Sending power-off command to {SSH_USER}@{SSH_IP}...")
    try:
        subprocess.run(["ssh", "-t", f"{SSH_USER}@{SSH_IP}", "sudo shutdown -h now"], check=True)
    except subprocess.CalledProcessError as e:
        print(f"Failed to shut down server. (exit code {e.returncode})")
    except FileNotFoundError:
        print("Error: 'ssh' command not found.")
    except KeyboardInterrupt:
        print("Operation cancelled.")


def show_menu():
    print("QUbuntu: Quickly access everything related to your Ubuntu Server")
    print(f"""

0. Server Boot

1. Connect SSH (Default set to:
   user: {SSH_USER}
   ip:   {SSH_IP})

2. Launch CasaOS

3. Launch Jellyfin

4. Launch Router website (default: {ROUTER_URL})

5. Server Power-off

Type 'exit' to quit.
""")


def main():
    while True:
        show_menu()
        choice = input("Select an option: ").strip().lower()

        if choice == "1":
            connect_ssh()
        elif choice == "2":
            open_url(CASAOS_URL, "CasaOS")
        elif choice == "3":
            open_url(JELLYFIN_URL, "Jellyfin")
        elif choice == "4":
            open_url(ROUTER_URL, "Router website")
        elif choice == "5":
            server_power_off()
        elif choice == "0":
            server_boot()
        elif choice == "exit":
            sys.exit(0)
        else:
            print("Invalid option, try again.")

        input("\nPress Enter to return to the menu...")


if __name__ == "__main__":
    main()
