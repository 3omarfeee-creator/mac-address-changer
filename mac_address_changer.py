#!/usr/bin/env python3
import os
import re
import subprocess
import sys
from optparse import OptionParser

MAC_REGEX = re.compile(r"^([0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}$")


def run(command):
    return subprocess.run(command, capture_output=True, text=True, check=False)


def get_current_mac(interface):
    result = run(["ifconfig", interface])
    if result.returncode != 0:
        return None
    match = re.search(r"ether\s+([0-9A-Fa-f]{2}(?::[0-9A-Fa-f]{2}){5})", result.stdout)
    return match.group(1) if match else None


def change_mac(interface, mac_address):
    for command in (
        ["ifconfig", interface, "down"],
        ["ifconfig", interface, "hw", "ether", mac_address],
        ["ifconfig", interface, "up"],
    ):
        result = run(command)
        if result.returncode != 0:
            print(f"[-] Command failed: {' '.join(command)}")
            print(result.stderr.strip())
            return False
    return True


def main():
    parser = OptionParser(
        usage="usage: sudo %prog -i INTERFACE -m MAC_ADDRESS\n"
        "example: sudo %prog -i eth0 -m 00:11:22:33:44:55"
    )
    parser.add_option("-i", "--interface", dest="interface",
                      help="Interface whose MAC address will be changed")
    parser.add_option("-m", "--mac", dest="mac_address",
                      help="New MAC address (e.g. 00:11:22:33:44:55)")
    (options, arguments) = parser.parse_args()

    if not options.interface:
        parser.error("[-] Please specify an interface, use --help for more info")
    if not options.mac_address:
        parser.error("[-] Please specify a MAC address, use --help for more info")
    if not MAC_REGEX.match(options.mac_address):
        parser.error(f"[-] Invalid MAC address: {options.mac_address}")

    if os.geteuid() != 0:
        print("[-] Changing a MAC address requires root. Re-run with sudo.")
        sys.exit(1)

    old_mac = get_current_mac(options.interface)
    if old_mac is None:
        print(f"[-] Could not read MAC address for interface '{options.interface}'")
        sys.exit(1)

    print(f"[*] Current MAC address for {options.interface}: {old_mac}")
    if old_mac.lower() == options.mac_address.lower():
        print("[*] MAC address is already set to the requested value.")
        sys.exit(0)

    if not change_mac(options.interface, options.mac_address):
        sys.exit(1)

    new_mac = get_current_mac(options.interface)
    if new_mac and new_mac.lower() == options.mac_address.lower():
        print(f"[+] MAC address for {options.interface} changed from {old_mac} to {new_mac}")
    else:
        print(f"[-] MAC address did not change (still {new_mac})")
        sys.exit(1)


if __name__ == "__main__":
    main()
