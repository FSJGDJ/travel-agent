# 智能旅行助手

这是一个 Python 学习项目。`agent.py` 调用 DeepSeek 兼容接口、Tavily Search 和 wttr.in，查询天气并推荐旅行景点。

## 环境要求

- Python 3.10 或更高版本
- 可用的 DeepSeek API Key
- 可用的 Tavily API Key

## 安装

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## 配置

请在本地环境中设置真实值，不要把真实密钥写入源码或提交到 Git。

```powershell
$env:DEEPSEEK_API_KEY = "你的 DeepSeek API Key"
$env:TAVILY_API_KEY = "你的 Tavily API Key"
```

可选配置：

```powershell
$env:DEEPSEEK_BASE_URL = "https://api.deepseek.com"
$env:DEEPSEEK_MODEL = "你的模型名称"
```

## 运行

```powershell
python agent.py
```

运行测试：

```powershell
python -m unittest discover -s tests -v
```

## 上传 GitHub 前检查

```powershell
git status
git diff --cached
```

确认提交内容中不包含 API Key、私钥、`.env`、个人信息或不应公开的数据。

## 已知限制

- 旅行助手依赖外部网络服务。
- 模型必须遵守程序约定的 `Thought`/`Action` 文本格式。

## 许可证

本项目使用 [MIT License](LICENSE)。
