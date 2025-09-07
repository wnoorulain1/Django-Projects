# Django Multi-Tool Suite 

This repository contains a Django project that hosts a suite of three practical web applications: **Shorty**, **Kaam Karo**, and **Dictionary**. It serves as an example of how to build and structure a project with multiple, distinct applications.

-   **Shorty**: A simple and efficient URL shortener.
-   **Kaam Karo**: A straightforward to-do list manager to keep track of your tasks.
-   **Dictionary**: An online dictionary to look up word definitions.

## Features 

###  Shorty (URL Shortener)
-    Shorten long and cumbersome URLs into easy-to-share links.
-    Redirects shortened URLs to their original destination seamlessly.
-    Clean and minimalist user interface for quick shortening.

### Kaam Karo (To-Do List)
-    Full CRUD (Create, Read, Update, Delete) functionality for your tasks.
-    Mark tasks as completed or pending to track your progress.
-    A simple and effective tool for personal task management.

### Dictionary App
-    Look up definitions for any English word.
-    Fetches real-time data from a reliable dictionary API.
-    Displays definitions, phonetic transcriptions, and example sentences.

## Tech Stack 💻
* **Backend**: Django, Python
* **Database**: SQLite3 (default, configurable)

---

## Getting Started 

Follow these instructions to get a copy of the project up and running on your local machine for development and testing purposes.

### Prerequisites

Make sure you have the following installed on your system:
* **Python** (version 3.8 or higher)
* **pip** (Python package installer)
* **Git** (for cloning the repository)

### Installation & Setup

1.  **Clone the Repository**
    Open your terminal and clone the repository to your local machine.
    ```bash
    git clone [https://github.com/your-username/your-repository-name.git](https://github.com/your-username/your-repository-name.git)
    cd your-repository-name
    ```

2.  **Create and Activate a Virtual Environment**
    It's highly recommended to use a virtual environment to manage project dependencies.

    * For macOS/Linux:
        ```bash
        # Create a virtual environment named 'venv'
        python3 -m venv venv
        # Activate it
        source venv/bin/activate
        ```

    * For Windows:
        ```bash
        # Create a virtual environment named 'venv'
        python -m venv venv
        # Activate it
        .\venv\Scripts\activate
        ```

3.  **Install Required Packages**
    Install all the necessary libraries from the `requirements.txt` file.
    ```bash
    pip install -r requirements.txt
    ```
    > **Note**: If you don't have a `requirements.txt` file, you can create one with `pip freeze > requirements.txt` after installing Django.

4.  **Apply Database Migrations**
    Run the following command to create the database schema for the applications.
    ```bash
    python manage.py migrate
    ```

5.  **Create a Superuser**
    This will create an admin account, allowing you to access the Django admin panel.
    ```bash
    python manage.py createsuperuser
    ```
    You will be prompted to enter a username, email, and password.

6.  **Run the Development Server**
    You're all set! Start the Django development server.
    ```bash
    python manage.py runserver
    ```

---

## Usage 

Once the server is running, you can access the applications in your web browser:

* **Main Project Home**: `http://127.0.0.1:8000/`
* **Shorty (URL Shortener)**: `http://127.0.0.1:8000/shorty/`
* **Kaam Karo (To-Do List)**: `http://127.0.0.1:8000/kaam-karo/`
* **Dictionary App**: `http://127.0.0.1:8000/dictionary/`
* **Admin Panel**: `http://127.0.0.1:8000/admin/` (Log in with the superuser credentials you created).

---

Feel free to fork this project, open issues, and submit pull requests. Happy coding!
