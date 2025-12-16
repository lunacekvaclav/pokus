from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'dev-secret-change-me'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///reports.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


class Report(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=True)
    machine_id = db.Column(db.String(100), nullable=True)
    reported_by = db.Column(db.String(100), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    resolved = db.Column(db.Boolean, default=False)

    def __repr__(self):
        return f'<Report {self.id} {self.title}>'


@app.before_first_request
def ensure_db():
    db.create_all()


@app.route('/')
def index():
    reports = Report.query.order_by(Report.created_at.desc()).all()
    return render_template('index.html', reports=reports)


@app.route('/submit', methods=['GET', 'POST'])
def submit():
    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description')
        machine_id = request.form.get('machine_id')
        reported_by = request.form.get('reported_by')
        if not title:
            flash('Název hlášení je povinný', 'danger')
            return redirect(url_for('submit'))
        r = Report(title=title, description=description, machine_id=machine_id, reported_by=reported_by)
        db.session.add(r)
        db.session.commit()
        flash('Hlášení uloženo', 'success')
        return redirect(url_for('index'))
    return render_template('submit.html')


@app.route('/report/<int:report_id>')
def report_detail(report_id):
    r = Report.query.get_or_404(report_id)
    return render_template('detail.html', report=r)


@app.route('/resolve/<int:report_id>', methods=['POST'])
def resolve(report_id):
    r = Report.query.get_or_404(report_id)
    r.resolved = True
    db.session.commit()
    flash('Hlášení označeno jako vyřešené', 'success')
    return redirect(url_for('report_detail', report_id=report_id))


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
