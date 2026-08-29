# 🦙 LlamaNest — Local AI Chatbot

LlamaNest is a simple AI chatbot built using **Python, Streamlit, LangChain, and Ollama**. It uses the **Llama 3.2 3B** large language model to understand user queries and generate helpful responses locally.

The project demonstrates how an LLM can be integrated into a simple interactive web application using LangChain.

## 🚀 Features

* 💬 Interactive chatbot interface
* 🧠 Powered by Llama 3.2 3B
* 🔗 LangChain-based prompt and processing pipeline
* 🖥️ Built with Streamlit
* 🏠 Runs locally using Ollama
* ⚡ Simple and lightweight implementation
* 🔒 Queries can be processed locally without requiring a cloud LLM API

## 🛠️ Tech Stack

* **Python**
* **Streamlit**
* **LangChain**
* **Ollama**
* **Llama 3.2 3B**

## 🏗️ Architecture

```text
User
  ↓
Streamlit Interface
  ↓
ChatPromptTemplate
  ↓
LangChain Chain
  ↓
Ollama
  ↓
Llama 3.2 3B
  ↓
StrOutputParser
  ↓
AI Response

```

## 📂 Project Structure

```text
LlamaNest/
│
├── app.py
├── requirements.txt
└── README.md

```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/LlamaNest.git
cd LlamaNest

```

### 2. Create a virtual environment

```bash
python -m venv venv

```

Activate it on Windows:

```bash
venv\Scripts\activate

```

### 3. Install dependencies

```bash
pip install -r requirements.txt

```

### 4. Install Ollama

Download and install Ollama from the official website.

After installation, download the Llama 3.2 3B model:

```bash
ollama pull llama3.2:3b

```

You can test the model using:

```bash
ollama run llama3.2:3b

```

## ▶️ Run the Application

Start the Streamlit application:

```bash
streamlit run app.py

```

The application will open in your browser at:

```text
http://localhost:8501

```

## 💬 Example

**User:**

```text
What is Artificial Intelligence?

```

**LlamaNest:**

```text
Artificial Intelligence (AI) is a branch of computer
science focused on creating systems that can perform
tasks that normally require human intelligence.

```

## 🔄 How It Works

LlamaNest uses a simple LangChain pipeline:

```python
chain = prompt | llm | output_parser

```

The user's query is first inserted into the prompt template. The prompt is then sent to the **Llama 3.2 3B model through Ollama**. Finally, `StrOutputParser` converts the model output into a readable response that is displayed through Streamlit.

## 📸 Screenshots

### 🏠 LlamaNest Chatbot Interface

<img width="965" height="237" alt="Screenshot 2026-08-29 165218" src="https://github.com/user-attachments/assets/c0077c40-22b3-4607-9e51-85501425f265" />

### 💬 User Query Input

<img width="965" height="237" alt="Screenshot 2026-08-29 165258" src="https://github.com/user-attachments/assets/b284b41a-4412-4e96-8980-8b51f4a55547" />

### 🤖 AI-Generated Response

<img width="965" height="783" alt="Screenshot 2026-08-29 165536" src="https://github.com/user-attachments/assets/5b510aa2-dc95-4510-84d3-a00a12afa9eb" />

### 📖 Detailed AI Response

<img width="965" height="590" alt="Screenshot 2026-08-29 165557" src="https://github.com/user-attachments/assets/d6888be6-d2b2-4e90-b029-e328a6d08633" />


## 🎯 Learning Objectives

This project was created to understand:

* How local LLMs work
* How to run Llama 3.2 3B using Ollama
* LangChain prompt templates
* LangChain chains
* Streamlit application development
* Integrating an LLM into a Python application

## 🔮 Future Enhancements

* 💬 Chat history and multi-turn conversations
* 📄 PDF/document-based RAG
* 🔍 Source/document retrieval
* 🎨 Improved chatbot UI
* 🧠 Support for additional Ollama models
* ⚙️ Model selection from the Streamlit interface
* 📥 Conversation export

## 👩‍💻 Author

**Raga Sandhiya R**
