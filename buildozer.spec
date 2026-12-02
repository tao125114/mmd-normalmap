[app]

# ---------------------------------------------------------------------------
# 基本信息
# ---------------------------------------------------------------------------
# App 显示名（可以是中文）
title = My Kivy App

# 包名：package.domain + "." + package.name 组成 applicationId
# name 只能小写字母/数字/下划线，不能大写、不能连字符
package.name = mykivyapp
package.domain = org.example

# 源码目录（. 表示 buildozer.spec 所在目录）
source.dir = .

# 会被打进 APK 的文件后缀（逗号分隔，别加空格）
source.include_exts = py,png,jpg,jpeg,kv,atlas,json,ttf,otf,ttc,mp3,wav,ogg,zip,db

# 排除目录：务必排除 .git/.github，否则包体变大、扫描变慢
source.exclude_dirs = tests,test,doc,docs,bin,venv,.venv,env,.git,.github,.idea,.vscode,.buildozer,__pycache__

# 排除文件
source.exclude_patterns = license,LICENSE,README*,.gitignore,*.psd,*.pyc,*.pyo,*.log,*.md

# 版本号
version = 1.0.0

# Python 依赖（p4a 要交叉编译的清单）
# 1) 第一个必须是 python3
# 2) Kivy 钉死版本，避免上游更新导致 recipe 不匹配
requirements = python3,kivy==2.3.0

# ---------------------------------------------------------------------------
# Android（构建成败的核心）
# ---------------------------------------------------------------------------
# 自动接受 Android SDK license —— 这才是真正的开关（不存在 APP_ANDROID_ACCEPT_SDK_LICENSE 这个变量）
android.accept_sdk_license = True

# targetSdkVersion，Google Play 现在要求 >= 34
android.api = 34

# minSdkVersion，21 是最稳的起点，跑通后可自行提高
android.minapi = 21

# NDK 的 API level，一般与 minapi 一致
android.ndk_api = 21

# NDK 版本必须钉死，不钉的话上游默认值一变就炸
android.ndk = 25b

# 目标架构：arm64-v8a 覆盖现在的真机；要兼容老设备再加 armeabi-v7a（构建时间约 +60%）
android.archs = arm64-v8a

# 权限
android.permissions = INTERNET

# 方向：all / portrait / landscape / sensor
orientation = portrait

# 全屏（隐藏状态栏）：0 或 1
fullscreen = 0

# 应用私有存储（推荐，避免 Android 10+ 分区存储权限问题）
android.private_storage = True

# 启动 Activity（默认值，一般不用改）
android.entrypoint = org.kivy.android.PythonActivity

# ---------------------------------------------------------------------------
# 阶段二再打开（先跑通再美化）
# ---------------------------------------------------------------------------
# 图标必须是 512x512 PNG，放在仓库的 data/ 目录下
# icon.filename = %(source.dir)s/data/icon.png
# 启动图
# presplash.filename = %(source.dir)s/data/presplash.png
# android.presplash_color = #FFFFFF
# 去掉标题栏（SDK 34 下偶发资源报错，先注释）
# android.apptheme = @android:style/Theme.NoTitleBar
# 调试用 logcat 过滤
# android.logcat_filters = *:S python:D
# 想用 p4a 开发版排查上游 bug 时打开
# p4a.branch = develop

# ---------------------------------------------------------------------------
[buildozer]

# 日志级别 0=quiet 1=info 2=debug
log_level = 2

# 以 root 运行时是否警告（CI 不是 root）
warn_on_root = 1

# 产物输出目录 —— 对应 workflow 里的 bin/*.apk
bin_dir = ./bin
