[app]
title = Snake Adventure 2.0
package.name = snakeadventure
package.domain = org.kkivintan39
source.dir = .
source.include_exts = py
version = 1.0
requirements = python3,pygame
orientation = portrait
fullscreen = 1

[buildozer]
log_level = 2
warn_on_root = 1

[app:android]
android.api = _current_
android.minapi = 21
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True
