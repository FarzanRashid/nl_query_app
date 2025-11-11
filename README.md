# Natural Language Query Application

This is a web application that allows users to connect to their database and query it using natural language.

---

## Key Features

-  **Natural Language to SQL Conversion**  
    Users can ask questions in plain English (e.g., “Show customers who purchased before 2024”) and receive SQL-based results instantly.

-  **Database Connection Interface**  
    Users can connect and explore their own database tables.

-  **Customizable Query**  
    Users can control query behavior, such as result limits and filtering options.

---

## 🛠️ Technologies Used

- **Django** — Python web framework to build the backend

- **LangChain** — For natural language to SQL query generation

- **PostgreSQL** — Database management

- **HTML5, CSS3, JavaScript** — Frontend interface

---

## ⚙️  Installation & Setup

1. Clone the repository

    ```bash
    git clone https://github.com/your-username/nl_query_app.git
    cd nl_query_app
    ```
2. Create and activate a virtual environment
    ```bash
    python -m venv venv
    source venv/bin/activate    # On macOS/Linux
    venv\Scripts\activate       # On Windows
    ```

3. Install required dependencies

    ``pip install -r requirements.txt``


4. Create a .env file in the project root and add your configuration:
    ```bash
    OPENAI_API_KEY=your_api_key_here
    DATABASE_URL=your_database_connection_string
    ```
5. Run database migration command

    ``python manage.py migrate``


6. Start the development server

    ``python manage.py runserver``


7. Visit http://127.0.0.1:8000/home/ in your browser.
