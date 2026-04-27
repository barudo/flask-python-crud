# Flask Python CRUD Web Application

Upwork Task Id: 32607791

## Setup and Running the Application

This solution lives in the project root and uses SQLite through the included `customers.db` database file.

1. Open a terminal in the project root folder.

2. Create a virtual environment:

```bash
python3 -m venv .venv
```

3. Install the required Python packages:

```bash
.venv/bin/python -m pip install -r requirements.txt
```

4. Start the Flask development server:

```bash
.venv/bin/python app.py
```

5. Open the application in your browser:

```text
http://127.0.0.1:5000
```

6. Stop the server when you are finished by pressing `Ctrl+C` in the terminal where the server is running.

## Useful Pages

- Search page: <http://127.0.0.1:5000/>
- Browse all records: <http://127.0.0.1:5000/browse>
- Add record: <http://127.0.0.1:5000/add>

## Running a Quick Test

Run this command from the project root to verify the main CRUD flow:

```bash
.venv/bin/python smoke_test.py
```

## Job Description

I am looking for a programmer to recreate the attached CRUD Demo using Flask, Python, and SQLite (or MySQL). I included the `ELANCE-CRUD-DEMO` folder to give you an idea of the functionality I'm looking for. View the `index.html` file to begin. The Demo shows what I'm looking for in a final solution.

In addition to the standard CRUD features of Create, Read, Update, and Delete, I added a Search page (`index.html`). The `ELANCE-CRUD` folder is my attempt at programming the solution using Flask, Python, and SQLite. It does not work and contains errors, but I included it to give you an idea of just how new I am to Flask and Python.

I included an SQLite database (`customers.db`) with mock data in one table with some records to get you started.

## Files/Folders Attached

1. `/ELANCE-CRUD-DEMO` - This folder gives you an idea of the look and feel I'm looking for. The Search, Edit, Delete, and Add features do not work. View the `index.html` file to begin.

2. `/ELANCE-CRUD` - This folder is my attempt at programming using Flask/Python/SQLite, but it does not work and contains errors.

## Project Goal

My goal in having you develop this simple project is to learn from your code. Please add helpful comments to your code that will help me understand the flow of data.

## Requirements

- Please use function views instead of class-based views.
- Avoid JavaScript in forms if possible.
- Use the WTForms module, or something similar, to validate the form request fields.
- Include helpful comments in your code when possible.

## Acceptance Criteria

- Critical: Build a functional Flask (Python) web app using only function-based views.
- Critical: Implement full CRUD logic (Create, Read, Update, Delete) that matches the demo flow.
- Critical: Include a working Search feature exactly as demonstrated in the `ELANCE-CRUD-DEMO`.
- Critical: Use WTForms to handle and validate all user inputs.
- Critical: Install and run without errors using the provided requirements file.
- Critical: Include clear comments throughout the code to explain logic to a beginner.

I am not looking for you to create ultra-efficient code. I would rather have you use several lines of code to perform an operation and have it be easily understandable to a new/non-programmer than to write the same code that is only understandable to someone more experienced.

I used a Bootstrap theme as the foundation for this project. The original theme can be found here: <https://www.grocerycrud.com/v1.x/demo/bootstrap_theme_v4>. I removed so many features from the original that it's hardly recognizable. Focus on building a solution with the basic features of my Demo. My Demo probably contains some links to JavaScript and CSS files that can probably be removed.

I may have a few questions about your code after delivery. Please be open to briefly explaining some of the functionality if I have a question.

I look forward to your reply.
