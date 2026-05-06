# SQL Query Generator - AI Powered

An intelligent SQL Query Generator that converts natural language questions into SQL queries using **LangChain + Groq (LLaMA 3)**. Built with a premium dark-themed Streamlit UI.

## Features

- **Natural Language to SQL** - Ask questions in plain English, get SQL-powered answers
- **AI Agent** - Uses LangChain SQL Agent with Groq's LLaMA 3 model
- **Interactive Web UI** - Premium glassmorphism dark theme with Streamlit
- **Query History** - Track your previous questions and answers
- **Sample Database** - Pre-loaded with customers, products, and orders data
- **Real-time Processing** - Get answers in under 2 seconds

## Tech Stack

| Technology | Purpose |
|---|---|
| **LangChain** | AI Agent Framework |
| **Groq API** | LLaMA 3 Model (Ultra-fast inference) |
| **SQLAlchemy** | Database ORM |
| **SQLite** | Sample Database |
| **Streamlit** | Web UI Framework |
| **Python** | Backend Language |

## Project Structure

```
sql-generator/
|-- app.py                # Main AI agent logic
|-- database.py           # Sample database creation
|-- streamlit_app.py      # Premium Streamlit UI
|-- requirements.txt      # Python dependencies
|-- .env                  # API key (not in git)
|-- sales.db              # Generated SQLite database
|-- README.md             # Documentation
```

## Architecture

```
User Question (English)
        |
        v
  [Streamlit UI] --> [LangChain SQL Agent]
                            |
                     [Groq LLaMA 3 LLM]
                            |
                   [SQL Query Generated]
                            |
                  [SQLAlchemy executes on SQLite]
                            |
                        [Answer]
                            |
                     [Display in UI]
```

## Setup & Installation

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/sql-query-generator.git
cd sql-query-generator
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Set Up API Key
Create a `.env` file and add your Groq API key:
```
GROQ_API_KEY=your_groq_api_key_here
```
Get your free API key from: [Groq Console](https://console.groq.com/)

### 4. Initialize Database
```bash
python database.py
```

### 5. Run the Application
```bash
streamlit run streamlit_app.py
```

The app will open at `http://localhost:8501`

## Sample Questions

- Which city has the most customers?
- Top 3 products by total sales?
- Total revenue in February 2024?
- Which customer spent the most?
- Show all orders from Mumbai customers
- Average order value by product category

## Database Schema

### customers
| Column | Type |
|---|---|
| id | INTEGER (PK) |
| name | TEXT |
| city | TEXT |
| email | TEXT |

### products
| Column | Type |
|---|---|
| id | INTEGER (PK) |
| name | TEXT |
| category | TEXT |
| price | REAL |

### orders
| Column | Type |
|---|---|
| id | INTEGER (PK) |
| customer_id | INTEGER (FK) |
| product_id | INTEGER (FK) |
| quantity | INTEGER |
| total_amount | REAL |
| order_date | TEXT |

## How It Works

1. **User Input** - User types a question in natural English
2. **AI Processing** - LangChain SQL Agent sends the question to Groq's LLaMA 3 model
3. **SQL Generation** - The AI understands the intent and generates appropriate SQL query
4. **Query Execution** - SQLAlchemy executes the generated SQL on the SQLite database
5. **Response** - The result is formatted and displayed in the premium UI

## Screenshots

![SQL Query Generator UI](screenshot.png)

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License.

## Author

Built with passion using AI technologies.
