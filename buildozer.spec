[app]
android.skip_update = True

# App name shown under the icon
title = Calculator+

# package.domain + package.name = unique app ID
package.name = calculator
package.domain = org.test.com.qasim

# Folder containing main.py and icon.png
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json
source.exclude_dirs = bin,.buildozer,venv,__pycache__

version = 1.0

# The app only needs Python and Kivy
requirements = python3,kivy

# Launcher icon and loading screen
icon.filename = %(source.dir)s/icon.png
presplash.filename = %(source.dir)s/icon.png
android.presplash_color = #0C0E1B

orientation = portrait
fullscreen = 0

# 64-bit and 32-bit phones
android.archs = arm64-v8a, armeabi-v7a

android.allow_backup = True

# Needed when building with Python 3.14
p4a.branch = develop
android.api = 36
android.ndk = 29

# Output type for a debug build
android.debug_artifact = apk

# Uncomment to accept the Android SDK licences automatically
# android.accept_sdk_license = True


[buildozer]

# 2 = full log, useful when a build fails
log_level = 2
warn_on_root = 1
