# QUbuntu

**Q**uickly access everything related to your **Ubuntu** Server.

## Features:

- **Server Boot** - sends a WOL packet to awaken your server.
- **Connect SSH** - opens an SSH session using your configured user and IP. 2 Keystrokes.
- **Launch CasaOS** - opens the CasaOS web UI (for those who already have CasaOS).
- **Launch Jellyfin** - opens the Jellyfin web UI (for those who already have Jellyfin).
- **Launch Router website** - opens your router's admin page.
- **Server Power-off** - shuts the server down remotely over SSH.

## Requirements

- Python 3 (duh)
- PyYaml (config file)
- An OpenSSH client (registered on PATH)

Installation:

```bash
pip install pyyaml
```

## Setup process

1. Clone, download repository.
2. Copy `config.yaml` to `config.local.yaml` and fill in your details there (the local file is gitignored, so your server info never gets committed):
3. Run QUbuntu.py

## Additional notes

- **Server Boot** requires **Wake-on-LAN** to be enabled in your server's BIOS/UEFI and network interface settings, duh.
- The config file (`config.local.yaml`, or `config.yaml` as a fallback) and `QUbuntu.py` must stay in the same directory.
