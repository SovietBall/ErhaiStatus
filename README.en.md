<!-- SPDX-License-Identifier: BSD-2-Clause-Patent -->
# ErhaiStatus

[中文](README.md)

ErhaiStatus is a macOS menu bar utility: it shows live CPU, memory, network and power readings in the menu bar and opens a Control Center–style panel with the details.

<p>
  <img src="docs/images/oneplus.en.png" width="360" alt="ErhaiStatus on a OnePlus Pad 2 Pro with its device profile">
  <img src="docs/images/mac.en.png" width="360" alt="ErhaiStatus on a Mac without a device profile">
</p>

On the left, the panel of a OnePlus Pad 2 Pro with its [device profile](docs/PROFILE.en.md); on the right, the panel of a Mac. Both show sample data.

## Features

- Menu bar: CPU usage, memory usage, live network throughput and charging power. Throughput shows on one line or as upload and download in two rows; on battery, the power item can show the system's draw.
- Panel:
  - CPU: usage graph, cluster frequencies, load;
  - memory: pressure, app, wired and compressed memory, swap;
  - network: link type, rates and graph, session totals, interface address, packet counts;
  - power: charge, time remaining, charger and fast charging, input voltage and current, battery and system power, battery health, cycle count, temperature, thermal state;
  - hardware and system: GPU, display, storage, uptime, system version.
- Quick controls: Keep Awake, and reversed scrolling for mice and for trackpads. Each control sits in the panel or as its own menu bar item.
- Device profiles: add a device's own readings and switches to the panel, and buttons that restart into other operating systems.
- Customizing: menu bar items, panel modules, opening expanded, the refresh interval, opening at login.
- Update check: GitHub Releases at most once a day, without cookies or a disk cache.
- English and Simplified Chinese.

## Requirements

macOS 14 or later, on Apple silicon and Intel Macs.

## Installation

1. Download the latest `ErhaiStatus-<version>.zip` from [Releases](https://github.com/yzddmr6/ErhaiStatus/releases); the `.sha256` file of the same name checks it.
2. Unzip it and drag `ErhaiStatus.app` into the Applications folder.
3. The app has an ad-hoc signature, so macOS stops it the first time:
   - macOS 14: in Applications, right-click ErhaiStatus, choose Open, then click Open in the dialog.
   - macOS 15 and later: open it once, then go to System Settings → Privacy & Security and click Open Anyway near the bottom.

Open at Login can then be turned on under Customize in the panel.

Reversed scrolling needs the Accessibility permission. The first time you turn it on, follow the prompt to System Settings → Privacy & Security → Accessibility and allow ErhaiStatus. Every update of the app needs the permission again: remove ErhaiStatus from that list, turn reversed scrolling on once more and follow the prompt.

## Device profiles

ErhaiStatus works on any Mac as it is. A device with sensors that macOS's own interfaces do not read, with switches of its own, or with several operating systems installed can provide a device profile: a JSON5 file at `~/Library/Application Support/ErhaiStatus/profile.json5` or `/Library/Application Support/ErhaiStatus/profile.json5`. See [Device profiles](docs/PROFILE.en.md) for the format and [docs/examples/onepluspad-2pro.json5](docs/examples/onepluspad-2pro.json5) for a complete example.

## Building from source

The build needs a macOS SDK, clang, ld64, [rcodesign](https://github.com/indygreg/apple-platform-rs/releases), and lipo for more than one architecture. On a Mac, use the tools of Xcode or the Command Line Tools:

```sh
export SDK="$(xcrun --sdk macosx --show-sdk-path)" CC="$(xcrun -f clang)" LD="$(xcrun -f ld)" LIPO="$(xcrun -f lipo)"
export SIGNER=/path/to/rcodesign ARCHS="arm64 x86_64"
python3 build.py build    # writes build/ErhaiStatus.app
tests/run                 # runs every test
```

To cross-compile on Linux, point the same variables at the cross tools and run `build.py` the same way; the panel test in `tests/run` runs on a Mac. `ARCHS` defaults to `arm64`. When HEAD is on a `vX.Y.Z` tag the app carries that version; otherwise it is a development build with only the commit, which does not check for updates.

## Author

[yzddmr6](https://github.com/yzddmr6). ErhaiStatus was first written for the [onepluspad-2pro-macos](https://github.com/yzddmr6/onepluspad-2pro-macos) project.

## License

[BSD-2-Clause-Patent](LICENSE)
