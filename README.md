# OPL Manager Linux · v1.1.0

**English** | [Español](README_ES.md)

A native Linux desktop app for managing **Open PS2 Loader** game libraries for PlayStation 2. Organize games, manage cover art and edit per-game settings without Wine. An independent project inspired by **OPL Manager for Windows by danielb**.

![OPL Manager Linux with the default UGM theme](docs/screenshot.png)

**v1.1.0** fixes a crash when closing the app and makes browsing the library more responsive. [Changelog](CHANGELOG.md)

## Download and install

[Download the latest release](https://github.com/N3ruk/OPL-Manager-Linux/releases/latest). Both packages require **x86_64 Linux with glibc 2.35+** and bundle the app runtime.

| Package | How to use it |
| --- | --- |
| **DEB** · Debian/Ubuntu and compatible systems | Run `sudo apt install ./opl-manager-linux_1.1.0_amd64.deb` from the download directory, then open **OPL Manager Linux** from the app menu. |
| **AppImage** · portable | Mark the file as executable and open it. Without FUSE, launch it with `--appimage-extract-and-run`. |

## Get started

Open your OPL library or its `DVD`, `CD` or `POPS` folder. Choose a game to manage its cover art, configuration, cheats or virtual memory cards. The interface is in Spanish.

[User guide](docs/USAGE.md) · [Compatibility and troubleshooting](docs/USAGE.md#troubleshooting-and-removal) · [Build from source](docs/BUILD.md)

## License and credits

Application code: **GPL-3.0-or-later** ([LICENSE](LICENSE)). Thanks to danielb, the Open PS2 Loader contributors and the PCSX2 contributors. See [Third-party credits and licenses](THIRD_PARTY.md) for bundled components and data. This is not an official Sony, PCSX2 or OPL Manager project.
