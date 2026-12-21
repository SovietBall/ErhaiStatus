<!-- SPDX-License-Identifier: BSD-2-Clause-Patent -->
# ErhaiStatus

[English](README.en.md)

ErhaiStatus 是一个 macOS 菜单栏工具：在菜单栏显示 CPU、内存、网络和电源的实时读数，点开后是一个控制中心风格的详情面板。

<p>
  <img src="docs/images/oneplus.zh-Hans.png" width="360" alt="ErhaiStatus 在一加平板 2 Pro 上，使用设备配置">
  <img src="docs/images/mac.zh-Hans.png" width="360" alt="ErhaiStatus 在普通 Mac 上，不用设备配置">
</p>

左图是一加平板 2 Pro 使用[设备配置](docs/PROFILE.md)时的面板，右图是普通 Mac 的面板。两张图都是示例数据。

## 功能

- 菜单栏：CPU 占用、内存占用、实时网速、充电功率；网速可以单行显示，也可以上下行分两排；用电池时可以显示整机功耗。
- 详情面板：
  - CPU：占用曲线、各簇频率、负载；
  - 内存：压力、应用/联动/压缩内存、交换；
  - 网络：连接类型、上下行速率与曲线、累计流量、接口地址、报文计数；
  - 电源：电量、剩余时间、充电器与快充、输入电压电流、电芯与整机功率、电池健康度、循环次数、温度、温控状态；
  - 硬件与系统：GPU、屏幕、存储、运行时长、系统版本。
- 快捷开关：保持唤醒、鼠标滚动反向、触控板滚动反向。每个开关可以放在面板里，也可以单独放到菜单栏。
- 设备配置：给面板加上设备自己的读数和开关，以及重启到其他系统的按钮。
- 自定义：菜单栏项、面板模块、默认展开、刷新间隔、登录时打开。
- 更新检查：每天最多访问一次 GitHub Releases，不带 Cookie，不在磁盘上缓存。
- 简体中文和英文。

## 系统要求

macOS 14 或更新版本，Apple 芯片和 Intel 处理器的 Mac 都支持。

## 安装

1. 从 [Releases](https://github.com/yzddmr6/ErhaiStatus/releases) 下载最新的 `ErhaiStatus-<版本>.zip`，可以用同名的 `.sha256` 文件核对。
2. 解压，把 `ErhaiStatus.app` 拖进“应用程序”文件夹。
3. App 使用 ad-hoc 签名，第一次打开会被系统拦下：
   - macOS 14：在“应用程序”里右键点 ErhaiStatus，选“打开”，再在对话框里点“打开”。
   - macOS 15 及更新版本：先双击打开一次，再到“系统设置 → 隐私与安全性”，在页面下方点“仍要打开”。

之后可以在面板的“自定义”里勾选“登录时打开”。

滚动反向需要辅助功能权限。第一次打开滚动反向开关时，按系统提示到“系统设置 → 隐私与安全性 → 辅助功能”里允许 ErhaiStatus。每次更新 App 后都要重新授权：在这个列表里删掉 ErhaiStatus，再点一次滚动反向开关，按提示重新添加。

## 设备配置

ErhaiStatus 在任何 Mac 上都能直接用。一台设备如果有 macOS 自带接口读不到的传感器、需要自己的开关，或者装了多个系统，可以提供一个设备配置文件：一个 JSON5 文件，放在 `~/Library/Application Support/ErhaiStatus/profile.json5` 或 `/Library/Application Support/ErhaiStatus/profile.json5`。格式见[设备配置](docs/PROFILE.md)，完整的例子见 [docs/examples/onepluspad-2pro.json5](docs/examples/onepluspad-2pro.json5)。

## 从源码构建

需要一个 macOS SDK、clang、ld64、[rcodesign](https://github.com/indygreg/apple-platform-rs/releases)，构建多个架构时还需要 lipo。在 Mac 上用 Xcode 或 Command Line Tools 自带的工具：

```sh
export SDK="$(xcrun --sdk macosx --show-sdk-path)" CC="$(xcrun -f clang)" LD="$(xcrun -f ld)" LIPO="$(xcrun -f lipo)"
export SIGNER=/path/to/rcodesign ARCHS="arm64 x86_64"
python3 build.py build    # 生成 build/ErhaiStatus.app
tests/run                 # 运行全部测试
```

在 Linux 上交叉编译时，把这些变量指向对应的交叉工具即可，`build.py` 的命令相同；`tests/run` 里的面板测试要在 Mac 上运行。`ARCHS` 默认是 `arm64`。HEAD 正好在 `vX.Y.Z` 标签上时，App 带版本号；否则是开发版，只带提交号，也不检查更新。

## 作者

[yzddmr6](https://github.com/yzddmr6)。ErhaiStatus 最早为 [onepluspad-2pro-macos](https://github.com/yzddmr6/onepluspad-2pro-macos) 项目开发。

## 许可证

[BSD-2-Clause-Patent](LICENSE)
