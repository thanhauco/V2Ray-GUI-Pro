# V2Ray GUI Pro

A powerful, cross-platform GUI client for managing V2Ray, Xray, and sing-box proxies. Built with .NET and designed for ease of use across Windows, Linux, and macOS.

[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](https://www.gnu.org/licenses/gpl-3.0)
[![Chat on Telegram](https://img.shields.io/badge/Chat%20on-Telegram-brightgreen.svg)](https://t.me/thanhvu_v2ray)

---

## Features

-   **Multi-Protocol Support**: Works with VMess, VLESS, Trojan, Shadowsocks, SOCKS5, and more.
-   **Multiple Cores**: Supports [Xray-core](https://github.com/XTLS/Xray-core), [sing-box](https://github.com/SagerNet/sing-box), and other compatible cores.
-   **Cross-Platform**: Native builds for Windows, Linux (including `.deb` and `.rpm` packages), and macOS.
-   **Subscription Management**: Import and auto-update server configurations from subscription links.
-   **Intelligent Routing**: Advanced routing rules with support for GeoIP and GeoSite databases.
-   **Real-Time Statistics**: Monitor traffic, speed, and connection status in real-time.
-   **System Proxy Integration**: Automatically configure system-wide proxy settings.
-   **Global Hotkeys**: Quick access to common actions via customizable keyboard shortcuts.
-   **TUN Mode**: Transparent proxy via TUN device (requires elevated privileges).

---

## Architecture

### Application Layers

```
┌─────────────────────────────────────────────────────────────────┐
│                        V2Ray GUI Pro                            │
├─────────────────────────────────────────────────────────────────┤
│  ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐  │
│  │   WPF (Win)     │  │ Avalonia (macOS)│  │ Avalonia (Linux)│  │
│  │   v2ray-gui-    │  │  v2ray-gui-     │  │  v2ray-gui-     │  │
│  │   pro-win       │  │  pro-desktop    │  │  pro-desktop    │  │
│  └────────┬────────┘  └────────┬────────┘  └────────┬────────┘  │
│           │                    │                    │           │
│           └────────────────────┼────────────────────┘           │
│                                ▼                                │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │                      ServiceLib                             ││
│  │  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────────┐   ││
│  │  │ Handlers │ │  Models  │ │ Services │ │ Core Configs │   ││
│  │  └──────────┘ └──────────┘ └──────────┘ └──────────────┘   ││
│  └─────────────────────────────────────────────────────────────┘│
│                                │                                │
│                                ▼                                │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │                    Proxy Core Engine                        ││
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      ││
│  │  │  Xray-core   │  │   sing-box   │  │  v2ray-core  │      ││
│  │  └──────────────┘  └──────────────┘  └──────────────┘      ││
│  └─────────────────────────────────────────────────────────────┘│
└─────────────────────────────────────────────────────────────────┘
```

**Layer Descriptions:**

| Layer                 | Description                                                                                                                                                                                            |
| --------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **UI Layer**          | Platform-specific frontends. Windows uses WPF (`v2ray-gui-pro-win`), while macOS and Linux share an Avalonia-based UI (`v2ray-gui-pro-desktop`). Each provides native look-and-feel for its platform.  |
| **ServiceLib**        | The shared business logic layer containing handlers for user actions, data models for configurations, services for subscription management, and core configuration generators for each proxy protocol. |
| **Proxy Core Engine** | Pluggable backend supporting multiple proxy cores. Users can switch between Xray-core, sing-box, or v2ray-core depending on their needs and protocol support requirements.                             |

### Network Traffic Flow

```
┌──────────────────────────────────────────────────────────────────────────┐
│                           LOCAL MACHINE                                  │
│                                                                          │
│  ┌─────────┐     ┌────────────────┐     ┌─────────────────────────────┐ │
│  │ Browser │────▶│  System Proxy  │────▶│       V2Ray GUI Pro         │ │
│  │  /Apps  │     │  (HTTP/SOCKS)  │     │                             │ │
│  └─────────┘     └────────────────┘     │  ┌───────────────────────┐  │ │
│                                         │  │    Routing Engine     │  │ │
│                         OR              │  │  ┌─────┐ ┌─────────┐  │  │ │
│                                         │  │  │GeoIP│ │GeoSite  │  │  │ │
│  ┌─────────┐     ┌────────────────┐     │  │  └─────┘ └─────────┘  │  │ │
│  │   All   │────▶│   TUN Device   │────▶│  └───────────┬───────────┘  │ │
│  │ Traffic │     │   (Tunnel)     │     │              │              │ │
│  └─────────┘     └────────────────┘     │              ▼              │ │
│                                         │  ┌───────────────────────┐  │ │
│                                         │  │     Proxy Core        │  │ │
│                                         │  │  (Xray / sing-box)    │  │ │
│                                         │  └───────────┬───────────┘  │ │
│                                         └──────────────┼──────────────┘ │
└──────────────────────────────────────────────────────────────────────────┘
                                                         │
                    ┌────────────────────────────────────┼────────────────┐
                    │                                    ▼                │
                    │              ┌─────────────────────────────┐        │
                    │              │      ENCRYPTED TUNNEL       │        │
                    │              │  (VMess/VLESS/Trojan/SS)    │        │
                    │              └─────────────────────────────┘        │
                    │                           │                         │
                    │                           ▼                         │
                    │              ┌─────────────────────────────┐        │
                    │              │       REMOTE SERVER         │        │
                    │              │    (VPS / Cloud Instance)   │        │
                    │              └─────────────────────────────┘        │
                    │                           │                         │
                    │                           ▼                         │
                    │              ┌─────────────────────────────┐        │
                    │              │         INTERNET            │        │
                    │              │   (Target Websites/APIs)    │        │
                    │              └─────────────────────────────┘        │
                    │                        NETWORK                      │
                    └─────────────────────────────────────────────────────────────────┘
```

**Traffic Flow Stages:**

1.  **Local Machine**: Applications (browsers, APIs, etc.) send traffic either through the system proxy (HTTP/SOCKS5) or via TUN device for transparent proxying of all traffic.

2.  **Routing Engine**: Traffic is evaluated against routing rules using GeoIP (country-based IP routing) and GeoSite (domain-based routing) databases. This determines whether traffic should be proxied, sent directly, or blocked.

3.  **Proxy Core**: The selected core (Xray or sing-box) processes the traffic, applying the configured protocol and encryption.

4.  **Encrypted Tunnel**: Traffic is wrapped in an encrypted protocol layer (VMess, VLESS, Trojan, or Shadowsocks) before leaving your machine.

5.  **Remote Server**: Your VPS or cloud instance receives the encrypted traffic, decrypts it, and forwards it to the destination.

6.  **Internet**: The target website or API receives the request as if it originated from the remote server's IP address.

---

## Supported Platforms

| Platform | Architecture | Status    |
| -------- | ------------ | --------- |
| Windows  | x64, arm64   | ✅ Stable |
| Linux    | x64, arm64   | ✅ Stable |
| macOS    | x64, arm64   | ✅ Stable |

---

## Installation

### Windows

1. Download the latest release from the [Releases](https://github.com/thanhauco/v2ray-gui-pro/releases) page.
2. Extract the archive and run `v2ray-gui-pro.exe`.

### Linux

```bash
# Debian/Ubuntu
sudo dpkg -i v2ray-gui-pro_*.deb

# RHEL/Fedora
sudo rpm -i v2ray-gui-pro-*.rpm
```

### macOS

1. Download the `.dmg` file from [Releases](https://github.com/thanhauco/v2ray-gui-pro/releases).
2. Drag the app to your Applications folder.

---

## Quick Start

1. **Add a Server**: Click `Add` and choose a protocol (VMess, VLESS, Trojan, etc.), or import from clipboard/QR code.
2. **Set as Active**: Right-click a server and select "Set as active".
3. **Enable System Proxy**: Go to `Settings > System Proxy > Set system proxy`.
4. **Connect**: The proxy is now active. Check status in the main window.

---

## Building from Source

### Prerequisites

-   .NET 8.0 SDK or later
-   Visual Studio 2022 / JetBrains Rider / VS Code

### Build

```bash
cd v2ray-gui-pro
dotnet build
```

### Run

```bash
dotnet run --project v2ray-gui-pro-win  # Windows
dotnet run --project v2ray-gui-pro-desktop  # Linux/macOS
```

---

## Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository.
2. Create a feature branch: `git checkout -b feat/my-feature`.
3. Commit your changes with clear messages.
4. Push to your fork and open a Pull Request.

Please ensure your code follows the existing style and includes appropriate documentation.

---

## License

This project is licensed under the [GNU General Public License v3.0](LICENSE).

---

## Author

**Thanh Vu**
GitHub: [@thanhauco](https://github.com/thanhauco)

---

## Acknowledgments

-   [Xray-core](https://github.com/XTLS/Xray-core) - The core proxy engine.
-   [sing-box](https://github.com/SagerNet/sing-box) - Universal proxy platform.
-   [Avalonia](https://avaloniaui.net/) - Cross-platform .NET UI framework.
