[app]

# ---------------------------------------------------------------------------
# 基本信息（改动这些会导致 .buildozer 缓存失效，需要重新 clean 构建）
# ---------------------------------------------------------------------------
# (str) App 显示名，可以是中文，但别带换行
title = My Kivy App

# (str) 包名 / 域名，必须是合法 Java 包名
#   - domain 用反向域名，不含 http://
#   - name 只能小写字母、数字、下划线，不能有大写和连字符
# 最终 APK applicationId = package.domain + "." + package.name
package.name = mykivyapp
package.domain = org.example

# (str) 源码目录（. 表示 spec 所在目录）
source.dir = .

# (str) 会被打包进 APK 的文件后缀（逗号分隔，不要空格）
# kv/atlas 是 Kivy 的；json/ttf/otf/db 之类按需加
source.include_exts = py,png,jpg,jpeg,kv,atlas,json,ttf,otf,ttc,mp3,wav,ogg,zip,db

# (list) 排除目录 —— 一定要排除 .git/.github/venv，否则 APK 里会塞垃圾
source.exclude_dirs = tests,test,doc,docs,bin,venv,.venv,env,.git,.github,.idea,.vscode,.buildozer,__pycache__

# (list) 排除文件模式
source.exclude_patterns = license,LICENSE,README*,.gitignore,*.psd,*.pyc,*.pyo,*.log,*.md

# (str) 版本号，不要有空格；Android versionCode 会自动派生
version = 1.0.0

# (list) Python 依赖 —— 这就是 p4a 要交叉编译的清单
#   1) 必须第一个写 python3（或 python3.10）
#   2) Kivy 一定要钉死版本，否则 recipe 和你的代码可能不匹配
#   3) 纯 Python 包（requests 等）能跑，但带 C 扩展的包必须 p4a 有对应 recipe
#   4) 想加速迭代可以加 ",kivy" 相关源码路径，见文末"调试技巧"
requirements = python3,kivy==2.3.0

# (str) Kivy 启动时的入口 Activity（默认值，一般不用改）
android.entrypoint = org.kivy.android.PythonActivity

# (str) 图标：必须是 512x512 的 PNG，放在 source.dir 下
icon.filename = %(source.dir)s/data/icon.png

# (str) 启动图（splash），png
presplash.filename = %(source.dir)s/data/presplash.png

# (str) splash 背景色（HEX）
android.presplash_color = #FFFFFF

# ---------------------------------------------------------------------------
# Android 相关 —— 这一块是构建成败的关键
# ---------------------------------------------------------------------------
# (bool) 自动接受 Android SDK license。这个是真实存在的配置项，
#        对应我上一条说的"别再用 APP_ANDROID_ACCEPT_SDK_LICENSE 那个假变量"
android.accept_sdk_license = True

# (int) targetSdkVersion。Google Play 现在要求 >= 34
android.api = 34

# (int) minSdkVersion。Kivy 2.3 建议 21 起步；写 24 可以减少兼容性坑，
#        但会放弃 Android 5.0/5.1 设备
android.minapi = 24

# (int) NDK 的 API level，一般跟 minapi 保持一致
android.ndk_api = 24

# (str) NDK 版本 —— 必须钉死！不钉的话上游默认值变了就构建失败。
#       Kivy 2.3.0 / p4a 当前配套的是 25b
android.ndk = 25b

# (str) 目标架构。arm64-v8a 覆盖现在的真机；
#       armeabi-v7a 给老设备；x86_64 只有模拟器才需要。
#       加架构会显著拉长构建时间（每个架构都要编译一遍）
android.archs = arm64-v8a

# (list) 权限。INTERNET 是绝大多数 App 都要的
android.permissions = INTERNET

# (str) 屏幕方向：all / portrait / landscape / sensor
orientation = portrait

# (bool) 全屏（隐藏状态栏）
fullscreen = 0

# (bool) 应用私有存储（推荐 True，写文件走 app 目录，不用动态申请存储权限）
android.private_storage = True

# (bool) 允许 Android 备份（targetSdk>=30 时建议显式打开，否则部分构建会告警）
android.allow_backup = True

# (str) 应用主题，去掉标题栏（Kivy 应用基本都需要）
android.apptheme = @android:style/Theme.NoTitleBar

# (str) versionCode 策略：自动 / 手动
# android.numeric_version = 1

# (list) 额外的 Java 源文件 / jar / aar（用到 pyjnius 调第三方 SDK 时才需要）
# android.add_src =
# android.add_jars = foo.jar
# android.add_aars = bar.aar

# (list) gradle 依赖（形如 group:artifact:version）
# android.gradle_dependencies =

# (bool) 4KB page size 兼容（Android 15 起对 arm64 有要求，新的 p4a 支持）
# android.enable_androidx = True

# (list) logcat 过滤（调试用；正式包可以删掉这一行）
# android.logcat_filters = *:S python:D

# ---------------------------------------------------------------------------
# 高级：p4a / 构建调优
# ---------------------------------------------------------------------------
# (str) 想用 p4a 的 develop 分支可以打开（排查上游 bug 时才用）
# p4a.branch = develop

# (str) p4a 的本地路径（想改 recipe 时用）
# p4a.local_recipes = ./recipes

# (bool) 允许在 arm64 上编译时使用 4KB 页对齐
# android.copy_libs = 1

# ---------------------------------------------------------------------------
[buildozer]

# (int) 日志级别 0=quiet 1=info 2=debug
log_level = 2

# (int) 以 root 运行时是否警告（CI 里不是 root，保持默认）
warn_on_root = 1

# (str) 产物输出目录（对应 workflow 里的 bin/*.apk）
bin_dir = ./bin

# (bool) debug 构建的产物名带下划线时间戳之外，再保留固定的 -debug.apk
# android.debug_artifact = .debug

# (str) 打包日志位置
# log_dir = ./.buildozer/logs
