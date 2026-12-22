#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause-Patent
"""Build, bundle and ad-hoc sign ErhaiStatus.app into OUTPUT, on macOS or cross-compiling on another system.

The environment names the tools: SDK (a macOS SDK directory), CC (clang), LD (ld64), SIGNER (an rcodesign command
line), ARCHS (the architectures, default arm64) and LIPO (default lipo), which joins several into one binary.
The app's name, identifier, author and repository are defined here only; the app reads them from its Info.plist.
"""
import argparse
import json
import os
from pathlib import Path
import plistlib
import re
import shlex
import shutil
import subprocess

ROOT = Path(__file__).resolve().parent
NAME = 'ErhaiStatus'
IDENTIFIER = 'org.erhai.status'
AUTHOR = 'yzddmr6'
REPOSITORY = 'yzddmr6/ErhaiStatus'
MIN_MACOS = '14.0'
LANGUAGES = ('en', 'zh-Hans', 'zh-Hant')
SOURCES = ('Registry', 'Prefs', 'Profile', 'SystemMetrics', 'Controls', 'BootSwitch', 'UpdateChecker', 'MenuBarRenderer',
           'StatusPopoverView', 'main')
FRAMEWORKS = ('AppKit', 'Foundation', 'CoreFoundation', 'CoreGraphics', 'QuartzCore', 'CoreServices',
              'ApplicationServices', 'IOKit', 'ServiceManagement', 'SystemConfiguration')


def revision():
    """The version when HEAD is tagged vX.Y.Z, else empty, and HEAD's commit."""
    def git(*args):
        result = subprocess.run(['git', '-C', str(ROOT), *args], capture_output=True, text=True)
        return result.stdout.strip() if result.returncode == 0 else ''
    tags = git('tag', '--points-at', 'HEAD', '--list', 'v*').split()
    version = next((t[1:] for t in tags if re.fullmatch(r'v\d+\.\d+\.\d+', t)), '')
    return version, git('rev-parse', '--short=7', 'HEAD')


def info_plist(version, commit):
    info = {
        'CFBundleIdentifier': IDENTIFIER,
        'CFBundleExecutable': NAME,
        'CFBundleName': NAME,
        'CFBundlePackageType': 'APPL',
        'CFBundleIconFile': 'AppIcon',
        'CFBundleDevelopmentRegion': 'en',
        'CFBundleLocalizations': list(LANGUAGES),
        'LSMinimumSystemVersion': MIN_MACOS,
        'LSUIElement': True,
        'NSHighResolutionCapable': True,
        'NSHumanReadableCopyright': f'Copyright © 2026 {AUTHOR} · github.com/{REPOSITORY}',
        'NSAppleEventsUsageDescription': 'Restart the computer through loginwindow into the operating system you chose.',
        'ErhaiStatusAuthor': AUTHOR,
        'ErhaiStatusRepository': REPOSITORY,
    }
    # A release has a version; a development build has only the commit.
    if version:
        info['CFBundleShortVersionString'] = info['CFBundleVersion'] = version
    if commit:
        info['ErhaiStatusCommit'] = commit
    return info


def build(output, entitlements=None):
    sdk, cc, ld = os.environ['SDK'], os.environ['CC'], os.environ['LD']
    signer = shlex.split(os.environ['SIGNER'])
    archs = os.environ.get('ARCHS', 'arm64').split()
    sdk_version = json.loads((Path(sdk) / 'SDKSettings.json').read_text())['Version']
    output = Path(output).resolve()
    app = output / f'{NAME}.app'
    shutil.rmtree(app, ignore_errors=True)
    contents = app / 'Contents'
    (contents / 'MacOS').mkdir(parents=True)

    binaries = []
    for arch in archs:
        objects = output / 'obj' / arch
        objects.mkdir(parents=True, exist_ok=True)
        for name in SOURCES:
            subprocess.run([cc, '-target', f'{arch}-apple-macos{MIN_MACOS}', '-isysroot', sdk, '-Wall', '-Wextra',
                            '-Werror', '-O2', '-fobjc-arc', '-fblocks', '-I', ROOT / 'src',
                            '-c', ROOT / 'src' / f'{name}.m', '-o', objects / f'{name}.o'], check=True)
        binaries.append(objects / NAME)
        subprocess.run([ld, '-arch', arch, '-platform_version', 'macos', MIN_MACOS, sdk_version, '-syslibroot', sdk,
                        '-o', binaries[-1], *(objects / f'{name}.o' for name in SOURCES),
                        *(v for f in FRAMEWORKS for v in ('-framework', f)), '-lobjc', '-lSystem'], check=True)
    binary = contents / 'MacOS' / NAME
    if len(binaries) == 1:
        shutil.copyfile(binaries[0], binary)
    else:
        subprocess.run([os.environ.get('LIPO', 'lipo'), '-create', *binaries, '-output', binary], check=True)
    binary.chmod(0o755)

    (contents / 'Info.plist').write_bytes(plistlib.dumps(info_plist(*revision())))
    resources = contents / 'Resources'
    resources.mkdir()
    shutil.copyfile(ROOT / 'resources/AppIcon.icns', resources / 'AppIcon.icns')
    for lang in LANGUAGES:
        shutil.copytree(ROOT / f'resources/{lang}.lproj', resources / f'{lang}.lproj', copy_function=shutil.copyfile)

    sign = [*signer, 'sign', '--config-file', '/dev/null']
    if entitlements:
        sign += ['--entitlements-xml-file', str(entitlements)]
    subprocess.run([*sign, str(app)], check=True)
    return app


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('output', type=Path, help='the directory to write ErhaiStatus.app into')
    parser.add_argument('--entitlements', type=Path, help='entitlements plist to sign the app with')
    args = parser.parse_args()
    print(build(args.output, args.entitlements))
