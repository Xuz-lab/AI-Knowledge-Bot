
import os
import streamlit as st
from dotenv import load_dotenv
import requests
from pypdf import PdfReader
from docx import Document as DocxDocument

# 加载 DeepSeek API
load_dotenv()
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
DEEPSEEK_API_BASE = os.getenv("DEEPSEEK_API_BASE")

# ---------------------- 1. 通用读取所有文档 ----------------------
def read_all_docs():
    text = ""
    try:
        for file in os.listdir("./docs"):
            path = f"./docs/{file}"
            if file.endswith(".pdf"):
                reader = PdfReader(path)
                for page in reader.pages:
                    t = page.extract_text()
                    if t: text += t + "\n"
                    
            elif file.endswith(".docx"):
                doc = DocxDocument(path)
                for para in doc.paragraphs:
                    text += para.text + "\n"
                    
            elif file.endswith(".txt"):
                with open(path, "utf-8") as f:
                    text += f.read() + "\n"
    except:
        pass
    return text[:8000]  # 限制长度，确保API能处理

# ---------------------- 2. 调用 DeepSeek----------------------
def ask_deepseek(question, doc_text):
    headers = {
        "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
        "Content-Type": "application/json"
    }
    
    prompt = f"""
你是通用的文档问答助手，严格按下面规则回答：
1. 如果问题的答案在参考文档里有，**优先用参考文档里的内容回答**
2. 如果参考文档里没有，**用你自己的知识回答**（比如学校、公司、产品的信息，你自己知道的）
3. 不要说“文档里没有”，直接回答就行

参考文档：
{doc_text}

用户问题：{question}
"""
    
    data = {
        "model": "deepseek-chat",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.3
    }
    
    try:
        res = requests.post(
            f"{DEEPSEEK_API_BASE}/chat/completions",
            headers=headers,
            json=data
        )
        return res.json()["choices"][0]["message"]["content"]
    except Exception as e:
        return f"出错：{str(e)}"

# ---------------------- 通用界面 ----------------------
def main():
    st.title("📄 通用文档问答助手")
    st.write("把你的文档（PDF/Word/TXT）放进 docs 文件夹，直接提问！")
    
    # 读取所有文档
    doc_text = read_all_docs()
    if doc_text:
        st.success("✅ 已加载文档！")
    else:
        st.warning("⚠️ 请把你的文档放入 docs 文件夹")
        return
    
    # 提问
    question = st.text_input("你的问题：")
    
    if question:
        with st.spinner("DeepSeek 思考中..."):
            answer = ask_deepseek(question, doc_text)
        
        st.subheader("🤖 回答：")
        st.write(answer)

if __name__ == "__main__":
    main()