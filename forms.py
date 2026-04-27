from wtforms import BooleanField, Form, IntegerField, RadioField, StringField, TextAreaField
from wtforms.validators import Email, InputRequired, Length, NumberRange, Optional


class SearchForm(Form):
    """The search form from the demo home page."""

    Institution = StringField("Institution", validators=[Optional(), Length(max=50)])
    InvoiceNumber = StringField("Invoice Number", validators=[Optional(), Length(max=50)])
    Instructor = StringField("Instructor Name", validators=[Optional(), Length(max=50)])
    AdminKey = StringField("Instructor Key", validators=[Optional(), Length(max=50)])


class CustomerForm(Form):
    """Fields used by both the Add and Edit screens."""

    WebID = StringField("Web ID", validators=[Optional(), Length(max=100)])
    Institution = StringField("Institution", validators=[InputRequired(), Length(max=50)])
    InvoiceDate = StringField("Invoice Date", validators=[Optional(), Length(max=30)])
    Instructor = StringField("Instructor", validators=[InputRequired(), Length(max=50)])
    InvoiceNumber = StringField("Invoice Number", validators=[InputRequired(), Length(max=20)])
    Email = StringField("Instructor Email", validators=[Optional(), Email(), Length(max=50)])
    AdminKey = StringField("Instructor Key", validators=[InputRequired(), Length(max=20)])
    Usercode = StringField("User Code", validators=[Optional(), Length(max=20)])
    AdminCount = IntegerField(
        "Count",
        validators=[InputRequired(), NumberRange(min=0, max=999999)],
    )
    site_license_checkbox = BooleanField("Site License")
    site_license_date = StringField("SL Expire Date", validators=[Optional(), Length(max=30)])
    reflection_checkbox = BooleanField("Show Reflection Text")
    custom_message_checkbox = BooleanField("Show Custom Message")
    custom_message = TextAreaField("Custom Message", validators=[Optional()])
    show_extra_questions = RadioField(
        "Show Extra Questions",
        choices=[("Yes", "Yes"), ("No", "No")],
        default="Yes",
        validators=[InputRequired()],
    )
    Q91 = StringField("Question 91", validators=[Optional(), Length(max=200)])
    Q92 = StringField("Question 92", validators=[Optional(), Length(max=200)])


def is_checked(value):
    """Treat Yes/yes as checked because the seed data uses both styles."""
    return str(value or "").lower() == "yes"


def customer_to_form_data(customer):
    """Convert a SQLite row into data WTForms can display on the edit page."""
    return {
        "WebID": customer["WebID"] or "",
        "Institution": customer["Institution"] or "",
        "InvoiceDate": customer["InvoiceDate"] or "",
        "Instructor": customer["Instructor"] or "",
        "InvoiceNumber": customer["InvoiceNumber"] or "",
        "Email": customer["Email"] or "",
        "AdminKey": customer["AdminKey"] or "",
        "Usercode": customer["Usercode"] or "",
        "AdminCount": customer["AdminCount"] or 0,
        "site_license_checkbox": is_checked(customer["site_license_checkbox"]),
        "site_license_date": customer["site_license_date"] or "",
        "reflection_checkbox": is_checked(customer["reflection_checkbox"]),
        "custom_message_checkbox": is_checked(customer["custom_message_checkbox"]),
        "custom_message": customer["custom_message"] or "",
        "show_extra_questions": customer["show_extra_questions"] or "Yes",
        "Q91": customer["Q91"] or "",
        "Q92": customer["Q92"] or "",
    }


def cleaned_customer_data(form):
    """Return plain values ready to save in SQLite."""
    return {
        "WebID": form.WebID.data or "",
        "Institution": form.Institution.data,
        "InvoiceDate": form.InvoiceDate.data or "",
        "Instructor": form.Instructor.data,
        "InvoiceNumber": form.InvoiceNumber.data,
        "Email": form.Email.data or "",
        "AdminKey": form.AdminKey.data,
        "Usercode": form.Usercode.data or "",
        "AdminCount": form.AdminCount.data,
        "site_license_checkbox": "Yes" if form.site_license_checkbox.data else "",
        "site_license_date": form.site_license_date.data or "",
        "reflection_checkbox": "Yes" if form.reflection_checkbox.data else "",
        "custom_message_checkbox": "Yes" if form.custom_message_checkbox.data else "",
        "custom_message": form.custom_message.data or "",
        "show_extra_questions": form.show_extra_questions.data,
        "Q91": form.Q91.data or "",
        "Q92": form.Q92.data or "",
    }
