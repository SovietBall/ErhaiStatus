<!-- SPDX-License-Identifier: BSD-2-Clause-Patent -->
# Changelog

[中文](CHANGELOG.md)

## 1.0.1

2026-12-21

- In Dark Mode, the panel's cards could draw in light colors. Fixed.
- The credits in About overflowed their box and were cut off. Fixed.
- Snapshot mode (`-SnapshotPath`) renders at 2× with the panel's own background, corners and shadow; `-SnapshotAppearance light|dark` is new.

## 1.0.0

2026-12-21

The first release on its own. ErhaiStatus shipped with [onepluspad-2pro-macos](https://github.com/yzddmr6/onepluspad-2pro-macos) until now; from this version it is released separately and runs on any Mac.

- **Menu bar**: CPU usage, memory usage, live network throughput and charging power. Throughput shows on one line or as upload and download in two rows; on battery, the power item can show the system's draw instead.
- **Panel**: CPU (usage graph, cluster frequencies, load), memory (pressure, app, wired and compressed memory, swap), network (link type, rates and graph, session totals, interface address, packet counts), power (charge, time remaining, charger and fast charging, input voltage and current, battery and system power, battery health, cycle count, temperature, thermal state), and hardware and system (GPU, display, storage, uptime, system version). All parameters expand or collapse with one click.
- **Quick controls**: Keep Awake, and reversed scrolling for mice and for trackpads separately. Each can sit in the panel or as its own menu bar item.
- **Device profiles**: a JSON5 file adds a device's own readings (cluster frequencies, temperatures, GPU clock, display refresh rate and brightness, and more), its own switches, and buttons that restart into other operating systems. See [Device profiles](docs/PROFILE.en.md).
- **Customizing**: which items the menu bar shows, which modules the panel shows, whether it opens expanded, the refresh interval (1, 2, 5 or 10 seconds) and opening at login are all set in the panel; Reset Defaults clears only what you changed.
- **Update check**: at most once a day against GitHub Releases; a new version shows in the More menu with its release notes. Requests carry no cookies and nothing is cached on disk.
- **Languages**: English and Simplified Chinese.
