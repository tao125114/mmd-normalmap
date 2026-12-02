[app]

# 应用基本信息
title = MMDNormalMap
package.name = mmdnormalmap
package.domain = org.example
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,ttf
source.include_patterns = image/*
version = 0.1

# 依赖
requirements = python3,kivy,opencv,pillow

# ⬇️ 关键修改：接受许可协议
android.accept_sdk_license = True

# Android 配置
android.api = 33
android.minapi = 21
android.ndk = 25b
# android.sdk = 24  <-- 删掉这行，日志提示已废弃
android.sdk_tools = 26.1.1
android.buildtools = 30.0.3
android.use_aapt2 = True

# 权限
android.permissions = READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE

# 只打包 armeabi-v7a
android.archs = armeabi-v7a
