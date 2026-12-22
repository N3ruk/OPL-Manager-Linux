# OPL Manager Linux · v1.1.0

[English](README.md) | **Español**

Aplicación nativa de Linux para gestionar bibliotecas de **Open PS2 Loader** para PlayStation 2. Organiza juegos, gestiona carátulas y edita los ajustes de cada juego sin Wine. Es un proyecto independiente inspirado en **OPL Manager para Windows de danielb**.

![OPL Manager Linux con el tema UGM predeterminado](docs/screenshot.png)

**v1.1.0** corrige un fallo al cerrar la aplicación y mejora la fluidez al navegar por la biblioteca. [Historial de cambios](CHANGELOG_ES.md)

## Descargar e instalar

[Descarga la última versión](https://github.com/N3ruk/OPL-Manager-Linux/releases/latest). Ambos paquetes requieren **Linux x86_64 con glibc 2.35+** e incluyen las dependencias de la aplicación.

| Paquete | Cómo usarlo |
| --- | --- |
| **DEB** · Debian/Ubuntu y compatibles | Ejecuta `sudo apt install ./opl-manager-linux_1.1.0_amd64.deb` desde la carpeta de descarga y abre **OPL Manager Linux** en el menú de aplicaciones. |
| **AppImage** · portable | Da permiso de ejecución al archivo y ábrelo. Si no tienes FUSE, lánzalo con `--appimage-extract-and-run`. |

## Primeros pasos

Abre tu biblioteca OPL o su carpeta `DVD`, `CD` o `POPS`. Selecciona un juego para gestionar su carátula, configuración, trucos o tarjetas de memoria virtuales.

[Guía de uso](docs/es/USAGE.md) · [Compatibilidad y resolución de problemas](docs/es/USAGE.md#problemas-y-desinstalación) · [Compilar desde el código fuente](docs/es/BUILD.md)

## Licencia y créditos

Código de la aplicación: **GPL-3.0-or-later** ([LICENSE](LICENSE)). Gracias a danielb y a los colaboradores de Open PS2 Loader y PCSX2. Consulta los [créditos y licencias de terceros](THIRD_PARTY.md) para los componentes y los datos incluidos. Este proyecto no es oficial de Sony, PCSX2 ni OPL Manager.
