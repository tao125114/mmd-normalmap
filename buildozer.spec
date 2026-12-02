[app]
title = MMD NormalMap
package.name = mmdnorm
package.domain = org.mmdnorm
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 1.0
requirements = python3,kivy==2.2.1,pillow
orientation = portrait
fullscreen = 0
android.accept_sdk_license = True

android.permissions = READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE

# 恢复这个配置，不让它检查 root
[buildozer]
log_level = 2
warn_on_root = 1
