from flask import render_template, url_for, request, redirect
from models import db, Users, app


@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')


@app.route('/browse', methods=['GET', 'POST'])
def browse():
    users = Users.query.all()
    return render_template('browse.html', users=users)


@app.route('/searchResults', methods=['GET', 'POST'])
def searchResults():
    users = Users.query.all()
    return render_template('searchResults.html', users=users)


@app.route('/edit/<id>', methods=['GET', 'POST'])
def edit(id):
    users = Users.query.get_or_404(id)
    if request.form: 
        users.InvoiceNumber=request.form['InvoiceNumber']
        users.Institution=request.form['Institution']
        users.InvoiceDate=request.form['InvoiceDate']
        users.Instructor=request.form['Instructor']
        users.AdminKey=request.form['AdminKey']
        users.Email=request.form['Email']
        users.Usercode=request.form['Usercode']
        users.AdminCount=request.form['AdminCount']
        users.site_license_checkbox=request.form['site_license_checkbox']
        users.site_license_date=request.form['site_license_date']
        users.reflection_checkbox=request.form['reflection_checkbox']
        users.custom_message_checkbox=request.form['custom_message_checkbox']
        users.custom_message=request.form['custom_message']
        users.show_extra_questions=request.form['show_extra_questions']
        users.Q91=request.form['Q91']
        users.Q92=request.form['Q92']
        db.session.commit()
        return redirect(url_for('edit'))
    return render_template('edit.html', users=users)


@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.form: 
        new_user = Users(
        InvoiceNumber=request.form['InvoiceNumber'],
        Institution=request.form['Institution'],
        InvoiceDate=request.form['InvoiceDate'],
        Instructor=request.form['Instructor'],
        AdminKey=request.form['AdminKey'],
        Email=request.form['Email'],
        Usercode=request.form['Usercode'],
        AdminCount=request.form['AdminCount'],
        site_license_checkbox=request.form['site_license_checkbox'],
        site_license_date=request.form['site_license_date'],
        reflection_checkbox=request.form['reflection_checkbox'],
        custom_message_checkbox=request.form['custom_message_checkbox'],
        custom_message=request.form['custom_message'],
        show_extra_questions=request.form['show_extra_questions'],
        Q91=request.form['Q91'],
        Q92=request.form['Q92']
        )
        db.session.add(new_user)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('add.html')


@app.errorhandler(404)
def not_found(error):
    return render_template('404.html', msg=error), 404

    
if __name__ == '__main__':
    db.create_all()
    app.run(debug=True, port=5000, host='127.0.0.1')


