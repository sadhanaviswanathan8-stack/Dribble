# Dribbble Clone

A beginner-friendly Django project for a responsive Dribbble-inspired landing page.

## Run in VS Code

1. Open this folder in VS Code.
2. Open Terminal > New Terminal.
3. Create and activate a virtual environment:

   Windows:
   ```
   python -m venv venv
   venv\Scripts\activate
   ```

   macOS/Linux:
   ```
   python3 -m venv venv
   source venv/bin/activate
   ```

4. Install Django:
   ```
   pip install -r requirements.txt
   ```
5. Apply migrations:
   ```
   python manage.py migrate
   ```
6. Start the server:
   ```
   python manage.py runserver
   ```
7. Open http://127.0.0.1:8000/

Replace `YOUR REGISTER NUMBER` in `templates/gallery/home.html` before submitting.

Note: The sign-in/sign-up links are visual placeholders. The gallery is populated with sample data in `gallery/views.py`. Images load from Unsplash and need an internet connection.
