# 📞 Contact Manager API

A clean and simple REST API for managing a phone book and organizing contacts, built with asynchronous Python.

---

## 🛠 Tech Stack

* **Framework:** FastAPI
* **ORM:** SQLAlchemy 2.0 (Async)
* **Database:** SQLite
* **Data Validation:** Pydantic

---

## 📌 Features

* ✅ **Create Contact:** Add new entries with names, phone numbers, and details.
* ✅ **Get All Contacts:** Retrieve your entire phone book.
* ✅ **Get Contact by ID:** Fetch detailed information for a specific contact.
* ✅ **Update Contact:** Perform a full update on an existing contact's details.
* ✅ **Toggle Favorite Status:** Mark important contacts as favorites.
* ✅ **Delete Contact:** Permanently remove a contact from the database.
* ✅ **Search Functionality:** Easily look up contacts by name.

---

## 🚀 Installation & Setup

1. **Clone the repository and navigate to the project directory:**
   ```bash
   git clone [https://github.com/Ashkelon1337/contact-manager.git](https://github.com/Ashkelon1337/contact-manager.git)
   cd contact-manager
   ```
2. **Create and activate a virtual environment:**
    ```bash
    # On Windows    
    python -m venv venv
    venv\Scripts\activate
    
    # On Linux/macOS
    python3 -m venv venv
    source venv/bin/activate
    ```
3. **Install the required dependencies:**
    ```bash pip install -r requirements.txt```
4. **Start the FastAPI development server:**
   ```bash python main.py```
Explore the API Interactively:
Once the server is running, open your browser and navigate to the interactive Swagger UI to test the endpoints:
👉 http://127.0.0.1:8000/docs
