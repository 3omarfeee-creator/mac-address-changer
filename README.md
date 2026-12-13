# MAC Address Changer

A small command-line utility for Linux that changes the MAC address of a network interface, verifies that the change was applied, and reports the result.

## Features

- Change the MAC address of any network interface
- Validates the MAC address format before touching the interface
- Reads and displays the current MAC address first
- Verifies the change afterwards instead of trusting the command
- Clear error messages for missing arguments, invalid input, unknown interfaces, and missing privileges
- No third-party dependencies — standard library only

## Requirements

- Linux
- Python 3.8+
- `ifconfig` from `net-tools` (preinstalled on Kali Linux)
- Root privileges (changing a MAC address requires `CAP_NET_ADMIN`)

Install `net-tools` if `ifconfig` is missing:

```bash
sudo apt install net-tools
```

## Installation

```bash
git clone https://github.com/3omarfeee-creator/mac-address-changer.git
cd mac-address-changer
chmod +x mac_address_changer.py
```

## Usage

```bash
sudo python3 mac_address_changer.py -i INTERFACE -m MAC_ADDRESS
```

| Option | Description |
| --- | --- |
| `-i`, `--interface` | Network interface whose MAC address will be changed |
| `-m`, `--mac` | New MAC address in `XX:XX:XX:XX:XX:XX` format |
| `-h`, `--help` | Show usage information |

### Example

```bash
sudo python3 mac_address_changer.py -i eth0 -m 00:11:22:33:44:55
```

```
[*] Current MAC address for eth0: 08:00:27:4a:9c:1b
[+] MAC address for eth0 changed from 08:00:27:4a:9c:1b to 00:11:22:33:44:55
```

### Restoring the original address

Reboot, or bring the interface down and up again:

```bash
sudo ifconfig eth0 down && sudo ifconfig eth0 up
```

## How it works

1. Parses and validates the command-line arguments.
2. Confirms the script is running as root.
3. Reads the interface's current MAC address from `ifconfig`.
4. Brings the interface down, sets the new MAC address, and brings it back up.
5. Reads the MAC address again and reports whether the change took effect.

## Troubleshooting

| Problem | Cause / Fix |
| --- | --- |
| `ifconfig: command not found` | Install `net-tools` |
| `Could not read MAC address` | Wrong interface name — check with `ip link` |
| `Operation not permitted` | Run the script with `sudo` |
| MAC did not change | The interface or driver may not support MAC spoofing (common on some virtual/Wi-Fi adapters) |

## Disclaimer

This tool is intended for authorized security testing, privacy research, and lab use only. Only change the MAC address of devices and networks you own or have explicit permission to test. You are responsible for complying with all applicable laws and network policies.

## License

Released under the [MIT License](LICENSE).
