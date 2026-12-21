<!-- SPDX-License-Identifier: BSD-2-Clause-Patent -->
# ErhaiStatus

A lightweight macOS menu bar system monitor with quick controls.

[中文](README.md)

[![Latest release](https://img.shields.io/github/v/release/yzddmr6/ErhaiStatus?label=release)](https://github.com/yzddmr6/ErhaiStatus/releases/latest)
![macOS 14+](https://img.shields.io/badge/macOS-14%2B-blue)
![Apple silicon and Intel](https://img.shields.io/badge/Apple%20silicon%20%2B%20Intel-universal-blue)
[![License](https://img.shields.io/badge/license-BSD--2--Clause--Patent-green)](LICENSE)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/collapsed-dark.en.png">
    <img src="docs/images/collapsed-light.en.png" width="408" alt="The panel, collapsed">
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/expanded-dark.en.png">
    <img src="docs/images/expanded-light.en.png" width="408" alt="The panel with every parameter shown">
  </picture>
</p>

<p align="center">
  <a href="https://github.com/yzddmr6/ErhaiStatus/releases/latest"><img src="https://img.shields.io/badge/Download-ErhaiStatus-0a84ff?style=for-the-badge&logo=apple&logoColor=white" alt="Download ErhaiStatus"></a>
  <br>
  macOS 14 or later · one app for Apple silicon and Intel
</p>

## Highlights

- **Everything at a glance**: the menu bar shows CPU, memory, network throughput and charging power; the panel gathers cluster frequencies, memory pressure, network interfaces, the charger and battery health, and hardware and system details in one place.
- **Quick controls**: Keep Awake, scrolling direction and a device's own switches sit in the panel, and each can also be its own menu bar item, one click to toggle.
- **Mice and trackpads apart**: the scrolling direction of mice and of trackpads is set separately, so plugging in a mouse no longer means switching natural scrolling back and forth in System Settings.
- **Device profiles**: one JSON5 file adds a device's own sensor readings, switches and buttons that restart into other operating systems.
- **Light on resources**: about 0.1% of one core with the panel closed (the average of five minutes, measured on an Apple silicon Mac mini).

## Screenshots

**Menu bar**: CPU, memory, network throughput and charging power; the bolt is filled while fast charging.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/menubar-dark.en.png">
  <img src="docs/images/menubar-light.en.png" width="469" alt="The menu bar">
</picture>

**Customize**: which items the menu bar shows, which modules the panel shows, where quick controls go and the refresh interval, all set in the panel.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/customize-dark.en.png">
  <img src="docs/images/customize-light.en.png" width="408" alt="The Customize page">
</picture>

**About**: the versions, authors and project links of the app and the device profile.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/about-dark.en.png">
  <img src="docs/images/about-light.en.png" width="332" alt="About">
</picture>

**A Mac**: without a device profile, the panel shows what every Mac has.

<img src="docs/images/mac-expanded-light.en.png" width="408" alt="The panel on a Mac">

The screenshots show fixed sample data.

## Installation

1. Download `ErhaiStatus-<version>.zip` from [Releases](https://github.com/yzddmr6/ErhaiStatus/releases/latest); the `.sha256` file of the same name checks it.
2. Unzip it and drag `ErhaiStatus.app` into the Applications folder.
3. Open ErhaiStatus. The app has an ad-hoc signature and is not notarized by Apple, so macOS stops it the first time:
   - **macOS 14**: in Applications, right-click ErhaiStatus, choose Open, then click Open in the dialog.
   - **macOS 15 and later**: right-clicking no longer lets it through. Open it once, click Done in the alert, then go to System Settings → Privacy & Security, click Open Anyway near the bottom and confirm with your password.

   From then on it opens normally. To start it at login, turn on Open at Login under Customize in the panel.

**Accessibility permission**: only Flip Mouse and Flip Trackpad need it. The first time you turn either on, follow the prompt to System Settings → Privacy & Security → Accessibility and allow ErhaiStatus. macOS remembers the permission by the app's signature, and an ad-hoc signature differs from version to version, so macOS takes an updated app for a different program and the permission no longer applies. Every update therefore needs the permission again; the FAQ below says how.

## Device profiles

Some devices have sensors that macOS's own interfaces do not read, switches of their own, or several operating systems installed. A device profile is a JSON5 file that tells ErhaiStatus where to read such data and which switches and restart buttons to add. It goes at `~/Library/Application Support/ErhaiStatus/profile.json5` or `/Library/Application Support/ErhaiStatus/profile.json5`, and the app reads it at launch. A minimal example:

```json5
{
  schema: 1,
  device: { symbol: "ipad.landscape" },
  hardware: {
    cpu_temp: { iokit: "ExampleThermal", key: "cpu-temp-deci-c", scale: 0.1 },
    gpu_name: "Adreno 830",
    brightness: { iokit: "ExampleBacklight", key: "IODisplayParameters/brightness" },
    fast_charge: "VOOC",
  },
  default_prefs: { ExpandAllDetails: true },
}
```

See [Device profiles](docs/PROFILE.en.md) for the full format and [docs/examples/onepluspad-2pro.json5](docs/examples/onepluspad-2pro.json5) for the complete profile of the OnePlus Pad 2 Pro.

## FAQ

**Why does it need the Accessibility permission?**
Flip Mouse and Flip Trackpad change the direction of scroll events before other apps receive them, which macOS allows only to programs with the Accessibility permission. ErhaiStatus watches scroll events only while one of the two is on, and stops when both are off. Nothing else needs the permission.

**Reversed scrolling stopped working after an update. What now?**
In System Settings → Privacy & Security → Accessibility, select ErhaiStatus and click −; then turn reversed scrolling on once more in the panel and allow it at the prompt. [Installation](#installation) explains why.

**How much does it use?**
About 0.1% of one core with the panel closed. The menu bar refreshes at the interval you set (2 seconds by default) and the open panel every second; sampling stops while the display is off, the Mac sleeps or another user is active.

**Which systems does it support?**
macOS 14 and later. The release is a universal app that runs on Apple silicon and Intel Macs alike.

**Does it go online?**
Only to check for updates: at most once a day it reads GitHub Releases' public interface for a newer version. Requests carry no cookies, nothing is cached on disk and no usage data is sent. When a device profile names a platform project, that project's releases are checked the same way.

## Building from source

The build needs a macOS SDK, clang, ld64, [rcodesign](https://github.com/indygreg/apple-platform-rs/releases), and lipo for more than one architecture. On a Mac, use the tools of Xcode or the Command Line Tools:

```sh
export SDK="$(xcrun --sdk macosx --show-sdk-path)" CC="$(xcrun -f clang)" LD="$(xcrun -f ld)" LIPO="$(xcrun -f lipo)"
export SIGNER=/path/to/rcodesign ARCHS="arm64 x86_64"
python3 build.py build    # writes build/ErhaiStatus.app
tests/run                 # runs every test
```

To cross-compile on Linux, point the same variables at the cross tools and run `build.py` the same way; the panel test in `tests/run` runs on a Mac. `ARCHS` defaults to `arm64`. When HEAD is on a `vX.Y.Z` tag the app carries that version; otherwise it is a development build with only the commit, which does not check for updates.

Snapshot mode draws the panel into a PNG and quits, without a menu bar item or network access, which helps when reporting a problem:

```sh
/Applications/ErhaiStatus.app/Contents/MacOS/ErhaiStatus -SnapshotPath ~/Desktop/panel.png \
    -SnapshotExpanded YES -SnapshotAppearance dark
```

`-SnapshotCustomize YES` draws the Customize page; `-SnapshotAppearance` is `light` or `dark`, the system's appearance when omitted.

## Author and license

By [yzddmr6](https://github.com/yzddmr6). ErhaiStatus was first written for the [onepluspad-2pro-macos](https://github.com/yzddmr6/onepluspad-2pro-macos) project.

Released under the [BSD-2-Clause-Patent](LICENSE) license.
