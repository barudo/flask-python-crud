from flask import Flask, abort, flash, redirect, render_template, request, url_for

from database import (
    create_customer,
    delete_customer,
    get_customer,
    list_customers,
    search_customers,
    update_customer,
)
from forms import CustomerForm, SearchForm, cleaned_customer_data, customer_to_form_data


app = Flask(__name__)
app.config["SECRET_KEY"] = "dev-secret-key-change-me"


@app.route("/", methods=["GET"])
def index():
    """Show the search page, matching the demo's first screen."""
    form = SearchForm()
    return render_template("index.html", form=form)


@app.route("/search", methods=["POST"])
def search():
    """Validate the search form, then show matching records."""
    form = SearchForm(request.form)

    if not form.validate():
        return render_template("index.html", form=form), 400

    # WTForms gives us clean field values. The database layer builds the SQL.
    customers = search_customers(form.data)
    return render_template(
        "results.html",
        title="Search Results",
        customers=customers,
        total_count=len(customers),
    )


@app.route("/browse", methods=["GET"])
def browse():
    """Show every record in the SQLite database."""
    customers = list_customers()
    return render_template(
        "results.html",
        title="Browse All Records",
        customers=customers,
        total_count=len(customers),
    )


@app.route("/add", methods=["GET", "POST"])
def add():
    """Create a new record."""
    form = CustomerForm(request.form)

    if request.method == "POST" and form.validate():
        new_id = create_customer(cleaned_customer_data(form))
        flash("Record added successfully.")
        return redirect(url_for("edit", customer_id=new_id))

    return render_template("customer_form.html", title="Add", form=form, customer=None)


@app.route("/edit/<int:customer_id>", methods=["GET", "POST"])
def edit(customer_id):
    """Edit one existing record."""
    customer = get_customer(customer_id)
    if customer is None:
        abort(404)

    if request.method == "POST":
        form = CustomerForm(request.form)
        if form.validate():
            update_customer(customer_id, cleaned_customer_data(form))
            flash("Record updated successfully.")
            return redirect(url_for("edit", customer_id=customer_id))
    else:
        # On a GET request, pre-fill the form with the current database values.
        form = CustomerForm(data=customer_to_form_data(customer))

    return render_template("customer_form.html", title="Edit", form=form, customer=customer)


@app.route("/delete/<int:customer_id>", methods=["POST"])
def delete(customer_id):
    """Delete a record and return to the Browse screen."""
    customer = get_customer(customer_id)
    if customer is None:
        abort(404)

    delete_customer(customer_id)
    flash("Record deleted successfully.")
    return redirect(url_for("browse"))


@app.errorhandler(404)
def not_found(error):
    """Render a simple page when a record or route does not exist."""
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True, port=5000, host="127.0.0.1")
