[app]

# 应用基本信息
title = MMDNormalMap
package.name = mmdnormalmap
package.domain = org.example
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,ttf
source.include_patterns = image/*
version = 0.1

# 依赖（不要写 opencv-python，写 opencv）
requirements = python3,kivy,opencv,pillow

# Android 特定配置（解决 sdkmanager 问题的关键）
android.api = 33
android.minapi = 21
android.ndk = 25b
android.sdk = 24
android.sdk_tools = 26.1.1
android.buildtools = 30.0.3
android.use_aapt2 = True

# 权限（读写文件）
android.permissions = READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE

# 只打包 armeabi-v7a，减小体积并避免架构兼容问题
android.archs = armeabi-v7a
