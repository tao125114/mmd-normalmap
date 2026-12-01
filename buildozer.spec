[app]
title = MMD NormalMap
package.name = mmdnorm
package.domain = org.mmdnorm
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0
requirements = python3,kivy==2.3.0,pillow,numpy,pyjnius==1.4.2,androidstorage4kivy
orientation = portrait
fullscreen = 0
android.accept_sdk_license = True

android.permissions = READ_MEDIA_IMAGES,READ_EXTERNAL_STORAGE
android.api = 30
android.minapi = 24
android.ndk = 25b
android.archs = arm64-v8a, armeabi-v7a
android.allow_backup = True
android.sdk_path = /home/runner/.buildozer/android/platform/android-sdk

[buildozer]
log_level = 2
warn_on_root = 1
