import sqlite3
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "customers.db"


def get_connection():
    """Open a SQLite connection and return rows that act like dictionaries."""
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def list_customers():
    """Return all customer records for the Browse All Records screen."""
    connection = get_connection()
    customers = connection.execute(
        "SELECT * FROM users ORDER BY Institution"
    ).fetchall()
    connection.close()
    return customers


def search_customers(form_data):
    """Search using the same four fields shown on the demo search page."""
    query = "SELECT * FROM users WHERE 1 = 1"
    parameters = []

    # Each field is optional. When a field has a value, add a LIKE filter.
    if form_data["Institution"]:
        query += " AND Institution LIKE ?"
        parameters.append(f"%{form_data['Institution']}%")

    if form_data["InvoiceNumber"]:
        query += " AND InvoiceNumber LIKE ?"
        parameters.append(f"%{form_data['InvoiceNumber']}%")

    if form_data["Instructor"]:
        query += " AND Instructor LIKE ?"
        parameters.append(f"%{form_data['Instructor']}%")

    if form_data["AdminKey"]:
        query += " AND AdminKey LIKE ?"
        parameters.append(f"%{form_data['AdminKey']}%")

    query += " ORDER BY Institution"

    connection = get_connection()
    customers = connection.execute(query, parameters).fetchall()
    connection.close()
    return customers


def get_customer(customer_id):
    """Find one customer by primary key."""
    connection = get_connection()
    customer = connection.execute(
        "SELECT * FROM users WHERE id = ?",
        (customer_id,),
    ).fetchone()
    connection.close()
    return customer


def create_customer(data):
    """Insert one customer record using validated form data."""
    connection = get_connection()
    cursor = connection.execute(
        """
        INSERT INTO users (
            WebID, InvoiceNumber, Institution, InvoiceDate, Instructor,
            AdminKey, Email, Usercode, AdminCount, site_license_checkbox,
            site_license_date, reflection_checkbox, custom_message_checkbox,
            custom_message, show_extra_questions, Q91, Q92
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            data["WebID"],
            data["InvoiceNumber"],
            data["Institution"],
            data["InvoiceDate"],
            data["Instructor"],
            data["AdminKey"],
            data["Email"],
            data["Usercode"],
            data["AdminCount"],
            data["site_license_checkbox"],
            data["site_license_date"],
            data["reflection_checkbox"],
            data["custom_message_checkbox"],
            data["custom_message"],
            data["show_extra_questions"],
            data["Q91"],
            data["Q92"],
        ),
    )
    connection.commit()
    new_id = cursor.lastrowid
    connection.close()
    return new_id


def update_customer(customer_id, data):
    """Update one customer record using validated form data."""
    connection = get_connection()
    connection.execute(
        """
        UPDATE users
        SET
            WebID = ?,
            InvoiceNumber = ?,
            Institution = ?,
            InvoiceDate = ?,
            Instructor = ?,
            AdminKey = ?,
            Email = ?,
            Usercode = ?,
            AdminCount = ?,
            site_license_checkbox = ?,
            site_license_date = ?,
            reflection_checkbox = ?,
            custom_message_checkbox = ?,
            custom_message = ?,
            show_extra_questions = ?,
            Q91 = ?,
            Q92 = ?
        WHERE id = ?
        """,
        (
            data["WebID"],
            data["InvoiceNumber"],
            data["Institution"],
            data["InvoiceDate"],
            data["Instructor"],
            data["AdminKey"],
            data["Email"],
            data["Usercode"],
            data["AdminCount"],
            data["site_license_checkbox"],
            data["site_license_date"],
            data["reflection_checkbox"],
            data["custom_message_checkbox"],
            data["custom_message"],
            data["show_extra_questions"],
            data["Q91"],
            data["Q92"],
            customer_id,
        ),
    )
    connection.commit()
    connection.close()


def delete_customer(customer_id):
    """Delete one customer record."""
    connection = get_connection()
    connection.execute("DELETE FROM users WHERE id = ?", (customer_id,))
    connection.commit()
    connection.close()
