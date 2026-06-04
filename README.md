# 📚 DeepSeek 通用文档问答系统

## 📌 项目概述
本项目支持 `PDF、DOCX、TXT` 多格式本地文档加载，将文件放入`docs`文件夹作为数据源后，可实现以下两种问答逻辑：
1. ✅ **文档定向问答**：问题内容存在本地文档，优先依托上传文档原文精准作答；
2. 🌐 **外延拓展问答**：文档无相关信息时，调用DeepSeek自身预训练知识库自主解答拓展问题（如简历写明毕业院校，可继续询问院校排名、优势专业、办学实力等文档不存在内容）。

## 📂 项目结构
```
AI-Knowledge-Bot/
├── app.py          # 主程序
├── .env            # 存放DeepSeek API密钥
├── docs/           # 存放需要问答的本地文档（PDF/Word/TXT）
└── README.md       # 项目说明文档
```

## ⚙️ 环境配置
创建虚拟环境
```
conda create -n rag_demo python=3.10
```
激活环境
```
conda activate rag_demo
```
一键安装依赖
```
pip install streamlit python-dotenv pypdf python-docx requests
```
## 🔐 密钥配置
DEEPSEEK_API_KEY=你的DeepSeek密钥
DEEPSEEK_API_BASE=https://api.deepseek.com

## 🚀 项目运行
```
streamlit run app.py
```

## ☀ 运行预览
<img width="500" height="250" alt="2cc72451131181fdbd9239c3da98e4a0" src="https://github.com/user-attachments/assets/761ee7ec-5e88-48ce-b3b1-0c4af3a28b4a" />
<img width="500" height="250" alt="c4039f964ec8e85937d33db52997dd85" src="https://github.com/user-attachments/assets/3f5c75c3-47ac-4529-b3a0-833e68a5d4cd" />


