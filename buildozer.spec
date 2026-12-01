[app]
title = MMD NormalMap
package.name = mmdnorm
package.domain = org.mmdnorm
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0
requirements = python3,kivy==2.2.1,pillow,numpy
orientation = portrait
fullscreen = 0
android.accept_sdk_license = True

android.permissions = READ_MEDIA_IMAGES,READ_EXTERNAL_STORAGE
android.api = 30
android.minapi = 24
android.ndk = 23b
android.ndk_api = 24
android.archs = arm64-v8a
android.allow_backup = True

[buildozer]
log_level = 2
warn_on_root = 1
