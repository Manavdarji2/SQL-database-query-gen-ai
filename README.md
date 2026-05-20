# AtliQ Tees: Talk to a Database

This is an **end-to-end LLM project** based on **Google Generative AI (Text + Embeddings) and LangChain**.  
We are building a system that lets a store manager **query a MySQL database in natural language**.  

The system converts questions into SQL queries, executes them on the database, and returns accurate results.  

---

## 🛍️ Project Context
AtliQ Tees is a T-shirt store that sells **Adidas, Nike, Van Heusen, and Levi's**.  
They maintain their **inventory, sales, and discounts data** in a MySQL database.  

A store manager may ask:
- *"How many white Adidas t-shirts do we have in stock?"*  
- *"How much sales will we generate if we sell all XS size t-shirts after applying discounts?"*  

---

## 🚀 Project Highlights
- Natural language → SQL query conversion  
- **Google Generative AI (Embeddings + LLM)**  
- **LangChain** for orchestration  
- **ChromaDB** for semantic similarity & few-shot learning  
- **Streamlit** for user-friendly UI  
- MySQL backend for real data queries  

---

## ⚙️ Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/manav-darji-aiml/SQL-database-query-gen-ai.git
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up API Key:  
   Get a **Google Generative AI API key** from Google AI studio and save it in a `.env` file:
   ```env
   GOOGLE_API_KEY="your_api_key_here"
   ```

4. Set up the database:  
   Run the SQL script:
   ```sql
   database-quick-setup.sql
   ```

---

## ▶️ Usage

Run the Streamlit app:
```bash
streamlit run main.py
```

Ask questions like:
- *"How many total t-shirts are left in stock?"*  
- *"How many Nike XS white t-shirts are available?"*  
- *"What’s the total price of all S-size t-shirts?"*  
- *"How much sales will be generated if we sell all small Adidas shirts today after discounts?"*  

---

## 📂 Project Structure
```
main.py               # Streamlit application
langchain_helper.py   # LangChain logic
few_shots.py          # Few-shot prompt examples
requirements.txt      # Dependencies
.env                  # Google API key
database/             # MySQL setup scripts
```
