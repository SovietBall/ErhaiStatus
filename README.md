<!-- SPDX-License-Identifier: BSD-2-Clause-Patent -->
# ErhaiStatus

轻量的 macOS 菜单栏系统监控与快捷开关。

[English](README.en.md)

[![最新版本](https://img.shields.io/github/v/release/yzddmr6/ErhaiStatus?label=%E6%9C%80%E6%96%B0%E7%89%88%E6%9C%AC)](https://github.com/yzddmr6/ErhaiStatus/releases/latest)
![macOS 14+](https://img.shields.io/badge/macOS-14%2B-blue)
![Apple 芯片和 Intel](https://img.shields.io/badge/Apple%20%E8%8A%AF%E7%89%87%20%2B%20Intel-%E9%80%9A%E7%94%A8%E7%89%88-blue)
[![许可证](https://img.shields.io/badge/%E8%AE%B8%E5%8F%AF%E8%AF%81-BSD--2--Clause--Patent-green)](LICENSE)

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/collapsed-dark.zh-Hans.png">
    <img src="docs/images/collapsed-light.zh-Hans.png" width="408" alt="收起的面板">
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/images/expanded-dark.zh-Hans.png">
    <img src="docs/images/expanded-light.zh-Hans.png" width="408" alt="展开全部参数的面板">
  </picture>
</p>

<p align="center">
  <a href="https://github.com/yzddmr6/ErhaiStatus/releases/latest"><img src="https://img.shields.io/badge/%E4%B8%8B%E8%BD%BD-ErhaiStatus-0a84ff?style=for-the-badge&logo=apple&logoColor=white" alt="下载 ErhaiStatus"></a>
  <br>
  macOS 14 或更新版本 · 一个 App 同时支持 Apple 芯片和 Intel
</p>

## 亮点

- **一眼看全**：菜单栏显示 CPU、内存、网速和充电功率；点开面板，CPU 各簇频率、内存压力、网络接口、充电器与电池健康度、硬件与系统信息都在一处。
- **快捷开关**：保持唤醒、滚动方向和设备自己的开关放在面板里，每个开关也可以单独放到菜单栏，点一下即切换。
- **鼠标和触控板分开**：鼠标滚轮和触控板的滚动方向分别设置，接上外接鼠标时不必再去系统设置里来回切换“自然滚动”。
- **设备配置扩展**：一个 JSON5 文件就能给面板加上设备自己的传感器读数、开关和重启到其他系统的按钮。
- **资源占用低**：面板关闭时约占单核 0.1%（Apple 芯片 Mac mini 上实测 5 分钟的平均值）。

## 截图

**菜单栏**：CPU、内存、网速和充电功率，快充时闪电图标变为实心。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/menubar-dark.zh-Hans.png">
  <img src="docs/images/menubar-light.zh-Hans.png" width="478" alt="菜单栏">
</picture>

**自定义**：菜单栏显示哪些项、面板显示哪些模块、快捷开关放在哪里、刷新间隔，都在面板里设置。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/customize-dark.zh-Hans.png">
  <img src="docs/images/customize-light.zh-Hans.png" width="408" alt="自定义页">
</picture>

**关于**：App 和设备配置的版本、作者与项目链接。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/about-dark.zh-Hans.png">
  <img src="docs/images/about-light.zh-Hans.png" width="332" alt="关于">
</picture>

**普通 Mac**：不用设备配置时，面板显示每台 Mac 都有的内容。

<img src="docs/images/mac-expanded-light.zh-Hans.png" width="408" alt="普通 Mac 上的面板">

截图中的数据是固定的示例数据。

## 安装

1. 从 [Releases](https://github.com/yzddmr6/ErhaiStatus/releases/latest) 下载 `ErhaiStatus-<版本>.zip`，可以用同名的 `.sha256` 文件核对。
2. 解压，把 `ErhaiStatus.app` 拖进“应用程序”文件夹。
3. 打开 ErhaiStatus。App 是 ad-hoc 签名，没有经过 Apple 公证，第一次打开会被系统拦下：
   - **macOS 14**：在“应用程序”里右键点 ErhaiStatus，选“打开”，再在对话框里点“打开”。
   - **macOS 15 及更新版本**：右键打开已经不能放行。先双击打开一次，看到提示后点“完成”，再到“系统设置 → 隐私与安全性”，在页面下方点“仍要打开”，输入密码确认。

   之后照常打开即可。要开机自动运行，在面板的“自定义”里勾选“登录时打开”。

**辅助功能权限**：只有“鼠标反向”和“触控板反向”需要。第一次打开这两个开关时，按系统提示到“系统设置 → 隐私与安全性 → 辅助功能”里允许 ErhaiStatus。macOS 按 App 的签名记住这项授权，而 ad-hoc 签名每个版本都不同，系统会把更新后的 App 当成另一个程序，原来的授权随之失效。所以每次更新后都要重新授权，做法见下面的常见问题。

## 设备配置

有些设备的传感器 macOS 自带接口读不到，或者有自己的开关、装了多个系统。设备配置是一个 JSON5 文件，告诉 ErhaiStatus 从哪里读这些数据、加哪些开关和重启按钮，放在 `~/Library/Application Support/ErhaiStatus/profile.json5` 或 `/Library/Application Support/ErhaiStatus/profile.json5`，App 启动时读取。一个最小的例子：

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

完整格式见[设备配置](docs/PROFILE.md)，一加平板 2 Pro 的完整配置见 [docs/examples/onepluspad-2pro.json5](docs/examples/onepluspad-2pro.json5)。

## 常见问题

**为什么要辅助功能权限？**
“鼠标反向”和“触控板反向”要在滚动事件到达其他 App 之前改写它的方向，macOS 只允许获得辅助功能授权的程序这样做。只有打开其中一个开关时，ErhaiStatus 才会监听滚动事件，两个都关掉就停止监听。其他功能都不需要这项权限。

**更新后滚动反向失效怎么办？**
到“系统设置 → 隐私与安全性 → 辅助功能”，选中 ErhaiStatus，点“−”删掉；再在面板里点一次滚动反向开关，按提示重新允许。原因见[安装](#安装)。

**资源占用多少？**
面板关闭时约占单核 0.1%。菜单栏按设定的间隔刷新（默认 2 秒），面板打开时每秒刷新；屏幕关闭、系统睡眠或切换到其他用户时停止采样。

**支持哪些系统？**
macOS 14 及更新版本。发布包是通用 App，Apple 芯片和 Intel 处理器的 Mac 都能直接运行。

**会联网吗？**
只有更新检查会联网：每天最多一次读取 GitHub Releases 的公开接口，看有没有新版本。请求不带 Cookie，结果不在磁盘上缓存，不发送任何使用数据。设备配置里写了平台项目时，也用同样的方式检查那个项目的新版本。

## 从源码构建

需要 macOS SDK、clang、ld64、[rcodesign](https://github.com/indygreg/apple-platform-rs/releases)，构建多个架构时还需要 lipo。在 Mac 上用 Xcode 或 Command Line Tools 自带的工具：

```sh
export SDK="$(xcrun --sdk macosx --show-sdk-path)" CC="$(xcrun -f clang)" LD="$(xcrun -f ld)" LIPO="$(xcrun -f lipo)"
export SIGNER=/path/to/rcodesign ARCHS="arm64 x86_64"
python3 build.py build    # 生成 build/ErhaiStatus.app
tests/run                 # 运行全部测试
```

在 Linux 上交叉编译时，把这些变量指向对应的交叉工具，`build.py` 的用法相同；`tests/run` 里的面板测试要在 Mac 上运行。`ARCHS` 默认是 `arm64`。HEAD 正好在 `vX.Y.Z` 标签上时，App 带版本号；否则是开发版，只带提交号，也不检查更新。

截图模式把面板画成 PNG 后退出，不显示菜单栏图标，也不联网，方便报告问题时附上：

```sh
/Applications/ErhaiStatus.app/Contents/MacOS/ErhaiStatus -SnapshotPath ~/Desktop/panel.png \
    -SnapshotExpanded YES -SnapshotAppearance dark
```

`-SnapshotCustomize YES` 画自定义页，`-SnapshotAppearance` 取 `light` 或 `dark`，不给时跟随系统。

## 作者与许可证

作者 [yzddmr6](https://github.com/yzddmr6)。ErhaiStatus 最早为 [onepluspad-2pro-macos](https://github.com/yzddmr6/onepluspad-2pro-macos) 项目开发。

按 [BSD-2-Clause-Patent](LICENSE) 许可发布。
