---
name: voice-reply
description: 每当需要把回复或任意文本转成自然语音——用户看文字累、要求"语音告诉我"、要求"念出来"、或任何需要 TTS 朗读中文内容的场景。使用 edge-tts 生成高质量中文语音（默认晓晓音色），支持长文本自动分块合成。适用于 WorkBuddy 对话中每轮附带语音、生成有声文稿、朗读报告等任务。
agent_created: true
---

# Voice Reply

## 用途

把文本转成自然流畅的中文语音（mp3）。基于 edge-tts（微软在线语音），无需本地语音包，中文音色自然。核心脚本会自动安装依赖、自动切分长文本、自动合并成单个文件。

## 何时使用

- 用户明确要求"用语音告诉我""念给我听""每轮回复都配语音"
- 用户看文字困难或偏好听觉获取信息
- 需要把报告、文档、回复内容转成有声文件
- 任何 TTS / 文本转语音需求

## 快速使用

调用 bundled 脚本（路径为本 skill 目录下的 `scripts/speak.py`）：

```bash
python <skill-dir>/scripts/speak.py --text "要念的内容"
```

参数：
- `--text`：直接传文本。若文本含引号、换行等特殊字符，改用 `--text-file`
- `--text-file`：从 UTF-8 文本文件读取内容（推荐用于长文本）
- `--output`：输出 mp3 路径。**默认自动生成带时间戳的文件名**（如 `小布说_233049.mp3`）。⚠️ 不要为每轮回复固定用同一个文件名——播放器/预览面板会缓存旧音频，导致只听到第一次的短版本。每轮必须用唯一文件名。
- `--voice`：音色 ID，默认 `zh-CN-XiaoxiaoNeural`（晓晓，女声温暖）

### 处理长文本或特殊字符

文本较长（>450 字）或含复杂引号时，先写入临时文件再传给脚本：

```bash
python -c "open('tts_input.txt','w',encoding='utf-8').write('''实际文本''')"
python <skill-dir>/scripts/speak.py --text-file tts_input.txt --output "小布说.mp3"
```

脚本会自动按中文句号、问号、换行分句，逐块合成后合并为一个 mp3。

## 可用音色

常用中文音色：
- `zh-CN-XiaoxiaoNeural` — 晓晓，女声温暖（默认）
- `zh-CN-XiaoyiNeural` — 晓伊，女声活泼
- `zh-CN-YunxiNeural` — 云希，男声阳光
- `zh-CN-YunjianNeural` — 云健，男声激情

列出全部音色：`python -m edge_tts --list-voices`

## 在 WorkBuddy 对话中每轮附带语音

当用户要求"每轮回复都语音播报"时：

1. 把本轮回复的核心内容（做了什么、发现什么、结论）整理成口语化短句
2. 用脚本生成 mp3，**不指定 `--output`**，让它自动生成带时间戳的唯一文件名
3. 用 `present_files` 展示该 mp3，用户点开播放
4. 文字回复压缩为要点——语音是主要传递方式，文字是补充

注意：语音不会自动播放，客户端限制需用户手动点开。每轮由助手主动生成；若某轮遗漏，用户说"语音"即补。

## 资源

- `scripts/speak.py` — 语音生成核心脚本（自动装依赖、分块、合成）

## 依赖

- Python 3.8+
- edge-tts（脚本在缺失时自动 pip 安装）
- 联网（edge-tts 调用微软在线语音服务）
