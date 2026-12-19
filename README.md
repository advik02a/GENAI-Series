GENAI-Series

A hands-on learning journey into **Generative AI, Large Language Models (LLMs), LangChain, and AI Agents**.

This repository contains my learning notes, Jupyter notebooks, experiments, and practical implementations while exploring Generative AI concepts using Python and modern AI frameworks.

## 📚 Topics Covered

- Introduction to Large Language Models (LLMs)
- LangChain Fundamentals
- Prompt Engineering and Prompt Templates
- Prompt Chains
- Conversational Memory
- Structured Output
- Working with Local LLMs using Ollama
- Groq LLM Integration
- Streaming LLM Responses
- AI Agents and Tool Integration
- Google Search Integration
- SQL Agents

## 🛠️ Technologies & Tools

- Python
- LangChain
- LangGraph
- OpenAI
- Groq
- Ollama
- Google Serper API
- SQL
- Jupyter Notebook

## 💻 Applications

| Application | Description |
|---|---|
| Q&A Bot | Basic question-answering application using an LLM |
| Google Search Agent | AI agent integrated with Google Search |
| Groq Q&A Bot | Question-answering application powered by Groq |
| SQL Agent | AI agent for interacting with SQL databases |

## 📂 Repository Structure

```text
GENAI-Series/
│
├── apps/
│   ├── 1_qna_bot.py
│   ├── 2_google_agent.py
│   ├── 3_qna_bot_with_groq.py
│   └── 4_sql_agent.py
│
├── notebooks/
│   ├── 1_basic_langchain_with_openai.ipynb
│   ├── 2_basic_langchain_with_openai.ipynb
│   ├── 2_prompts_chain.ipynb
│   ├── 3_basic_memery_with_langchain.ipynb
│   ├── 4_structured_output.ipynb
│   ├── 5_ollama_langchain.ipynb
│   ├── 6_groq_langchain.ipynb
│   ├── 7_streaming_response.ipynb
│   └── 8_basic_agents.ipynb
│
├── 9_google_search_agent.ipynb
├── requirements.txt
└── README.md
```

## ⚙️ Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/advik02a/GENAI-Series.git
```

### 2. Navigate to the project directory

```bash
cd GENAI-Series
```

### 3. Create a virtual environment

```bash
python -m venv env
```

### 4. Activate the environment

**Windows PowerShell:**

```powershell
.\env\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure API keys

Create a `.env` file in the project root and add the required API credentials.

```env
OPENAI_API_KEY=your_openai_api_key
GROQ_API_KEY=your_groq_api_key
SERPER_API_KEY=your_serper_api_key
```

Only add the API keys required by the application you're running. Never share your actual API keys.

##  Learning Goals

- Understand how LLMs work and integrate them into applications.
- Explore prompt engineering and LangChain.
- Build AI agents capable of using external tools.
- Implement conversational memory and streaming.
- Develop practical Generative AI applications.

## 📈 Progress

This repository is continuously updated as I learn and implement new Generative AI concepts.

More experiments, notebooks, and projects will be added along the way.

---

**Learning by building, experimenting, and improving! **
