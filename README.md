# voice-reply

让 WorkBuddy 把回复转成自然语音的 Skill。基于 edge-tts，中文音色自然，无需本地语音包。

## 功能

- 文本转中文语音（mp3），默认晓晓女声
- 长文本自动分句、分块、合并成单个文件
- 依赖缺失时自动安装 edge-tts

## 安装

### 方式一：直接下载 zip（推荐）

1. 下载 `voice-reply.zip`
2. 解压到 WorkBuddy 的 skills 目录：
   - Windows: `C:\Users\<你的用户名>\.workbuddy\skills\`
   - macOS / Linux: `~/.workbuddy/skills/`
3. 解压后应得到 `skills/voice-reply/` 文件夹，内含 `SKILL.md`
4. 重启 WorkBuddy，或开新会话即可生效

### 方式二：从源码安装

把本仓库 clone 到 `~/.workbuddy/skills/voice-reply/`，保持 `SKILL.md` 在根目录。

## 使用

安装后，对 WorkBuddy 说类似：

- "用语音告诉我"
- "念给我听"
- "每轮回复都配语音"

详细用法和音色选项见 `SKILL.md`。

## 依赖

- Python 3.8+
- 联网（edge-tts 调用微软在线语音服务）
- edge-tts（脚本自动安装，无需手动装）

## 文件结构

```
voice-reply/
├── SKILL.md          # Skill 定义与使用说明
├── README.md         # 本文件
├── voice-reply.zip   # 打包好的安装包
└── scripts/
    └── speak.py      # 语音生成脚本
```
