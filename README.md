# 🚀 AI-Powered LinkedIn Post Generator

An AI-powered LinkedIn Post Generator built using **Llama, LangChain, ChromaDB, and Streamlit**. This application generates personalized LinkedIn posts based on user-selected topics, writing styles, languages, and post lengths using Retrieval-Augmented Generation (RAG) and Few-Shot Prompting.

---

## 📌 Features

- Generate LinkedIn posts on various topics
- Multiple writing styles:
  - Educational
  - Storytelling
  - Opinion
  - Tutorial
  - Motivational
  - News
  - Career Advice
- Language support:
  - English
  - Sinhala
- Adjustable post length:
  - Short
  - Medium
  - Long
- Few-shot learning using curated LinkedIn posts
- Metadata extraction and categorization
- Interactive Streamlit user interface
- AI-powered content generation with Llama

---

## 🛠️ Tech Stack

- Python
- Llama (Groq)
- LangChain
- ChromaDB
- Streamlit
- Pandas
- JSON

---

## 🏗️ Project Workflow

1. Collect LinkedIn posts
2. Extract metadata such as:
   - Language
   - Writing Style
   - Category
   - Tags
3. Store processed posts
4. Retrieve relevant examples based on user selections
5. Generate new LinkedIn posts using Llama and Few-Shot Prompting
6. Display generated content through Streamlit

---

## 📂 Project Structure

```text
linkedin-post-generator/
│
├── data/
│   ├── raw_posts.json
│   └── processed_posts.json
│
├── main.py
├── preprocess.py
├── post_generator.py
├── few_shot.py
├── llm_helper.py
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd linkedin-post-generator
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Mac/Linux:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

---

## 🚀 Running the Application

### Preprocess Posts

```bash
python preprocess.py
```

### Launch Streamlit App

```bash
streamlit run main.py
```

---

## 📸 Application Features

### Generate Posts By

- Topic
- Language
- Writing Style
- Post Length

### Supported Styles

- Educational
- Storytelling
- Opinion
- Tutorial
- Motivational
- News
- Career Advice

---

## 🎯 Learning Outcomes

Through this project I gained hands-on experience in:

- Large Language Models (LLMs)
- Retrieval-Augmented Generation (RAG)
- Prompt Engineering
- Few-Shot Learning
- LangChain
- ChromaDB
- Streamlit Development
- AI Application Development

---

## 🙏 Acknowledgements

Special thanks to the following LinkedIn creators whose content inspired and supported the development of this project:

- Rashmi Dulashani
- Nisal Gunawardhana
- Kalyan KS

Their publicly shared content was used solely for educational purposes and style inspiration during the development of this project.

---

## 👨‍💻 Author

**Pawan Madushanka**

Computer Science Undergraduate | Data Science & AI Enthusiast

GitHub: https://github.com/YOUR_USERNAME

LinkedIn: https://linkedin.com/in/YOUR_PROFILE

---

⭐ If you found this project useful, feel free to star the repository.