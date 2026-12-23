雅思词汇真经 安卓项目
====================
1. 安装 Android Studio（免费，developer.android.com/studio）。
2. File → Open，选择 IELTSVocab 这个文件夹，等它自动同步（首次需联网下载依赖）。
3. 手机连电脑并开启 USB 调试，点绿色 ▶ 直接安装；
   或者 Build → Build App Bundle(s) / APK(s) → Build APK(s)，生成的 APK 在
   app/build/outputs/apk/debug/app-debug.apk，发到手机上安装即可。

发音：联网时播放有道词典真人发音（英音/美音），断网时改用手机自带的英语语音
（系统设置 → 文字转语音，需装好英语语音包）。
词库和音标都在 app/src/main/assets/ 里，离线可用。

在线编译（不用装 Android Studio）
--------------------------------
1. 登录 github.com，点右上角 + → New repository，名字随意（如 ielts-vocab），建好。
2. 在新仓库页面点 "uploading an existing file"，把 IELTSVocab 文件夹里的所有内容
   （包括 .github 文件夹）拖进去，点 Commit changes。
   注意：Windows 默认隐藏以点开头的文件夹，拖拽前在资源管理器“查看”里勾选“隐藏的项目”。
3. 打开仓库的 Actions 标签，等 “Build APK” 变成绿色对勾（约 3–5 分钟）。
4. 回到仓库首页，右侧 Releases 里下载 IELTS-Vocab.apk，发到手机安装。
