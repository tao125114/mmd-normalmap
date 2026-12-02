name: Build Kivy APK
on: [push, workflow_dispatch]

jobs:
  build:
    runs-on: ubuntu-latest
    # 关键：使用 Kivy 官方提供的固定版本镜像（2023年9月版，极其稳定）
    container:
      image: kivy/buildozer:2023.09.01
    steps:
      - uses: actions/checkout@v4

      - name: Build with Buildozer
        run: |
          # 在镜像内部直接同意协议并打包
          yes | sdkmanager --licenses || true
          buildozer android debug

      - name: Upload APK
        uses: actions/upload-artifact@v4
        with:
          name: kivy-apk
          path: bin/*.apk
