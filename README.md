# 🎵 AI Audio Separator

基于深度学习的音频分离工具，使用 Demucs 模型将音乐分离为人声、伴奏、鼓点、贝斯等音轨。

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-red.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## ✨ 功能特点

- 🎤 **人声分离**：将歌曲分离成人声和伴奏
- 🎸 **多轨分离**：支持4轨分离（人声、鼓、贝斯、其他）
- 🖥️ **图形界面**：简洁易用的 Tkinter GUI
- 🔧 **跨平台**：支持 Windows、macOS、Linux
- 📴 **本地运行**：完全离线，无需联网，保护隐私

## 📸 界面预览

```
┌─────────────────────────────────────┐
│       🎵  AI 音频分离工具            │
│       by 叫我空气作罢               │
├─────────────────────────────────────┤
│  选择音频文件: [________] [浏览]   │
├─────────────────────────────────────┤
│  分离模式: ○ 2stems (人声/伴奏)   │
│            ○ 4stems (人声/鼓/贝斯/其他) │
├─────────────────────────────────────┤
│  [🚀 开始分离]                     │
└─────────────────────────────────────┘
```

## 🛠️ 安装

### 环境要求

- Python 3.8+
- FFmpeg（音频处理必需）

### 安装步骤

1. **克隆项目**
```bash
git clone https://github.com/你的用户名/audio-separator
cd audio-separator
```

2. **安装 FFmpeg**

Windows 用户可以使用 winget：
```bash
winget install ffmpeg
```

或访问 [ffmpeg.org](https://ffmpeg.org/download.html) 下载安装。

3. **安装 Python 依赖**
```bash
pip install -r requirements.txt
```

4. **运行程序**
```bash
python audio_separator.py
```

## 📦 依赖

```
demucs>=4.0.0
torch>=2.0.0
torchaudio>=2.0.0
numpy>=1.20.0
soundfile>=0.12.0
sounddevice>=0.4.0
```

## 🎯 使用方法

1. 点击「浏览」选择要分离的音频文件（支持 mp3、wav、flac、m4a）
2. 选择分离模式：
   - **2stems**：分离成人声和伴奏
   - **4stems**：分离成人声、鼓、贝斯、其他
3. 设置输出目录（默认为文档/Music/音频分离结果）
4. 点击「开始分离」
5. 等待处理完成，点击「打开输出目录」查看结果

## 📁 输出文件

分离后的文件保存在 `{输出目录}/{歌曲名}/htdemucs/` 下：

| 文件 | 说明 |
|------|------|
| `vocals.wav` | 人声音轨 |
| `drums.wav` | 鼓点音轨 |
| `bass.wav` | 贝斯音轨 |
| `other.wav` | 其他乐器 |

## ⚙️ 技术实现

- **模型**：Demucs HTDemucs（基于 Transformer 的深度学习模型）
- **框架**：PyTorch、Torchaudio
- **GUI**：Tkinter
- **音频处理**：FFmpeg、libsox

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

MIT License

## 👤 作者

**叫我空气作罢**

---

如果这个项目对你有帮助，欢迎 star ⭐
