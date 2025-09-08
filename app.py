from flask import Flask, render_template, request, redirect, url_for, flash
from models import db, Partner
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///partners.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.secret_key = 'partner_management_secret_key'

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    partners = Partner.query.all()
    return render_template('index.html', partners=partners)

@app.route('/add_partner', methods=['GET', 'POST'])
def add_partner():
    if request.method == 'POST':
        try:
            partner = Partner(
                name=request.form['name'],
                partner_type=request.form['type'],
                director=request.form['director'],
                phone=request.form['phone'],
                rating=int(request.form['rating']),
                total_sales=float(request.form['total_sales'] or 0)
            )
            partner.update_discount()
            
            db.session.add(partner)
            db.session.commit()
            flash('Партнер успешно добавлен!', 'success')
            return redirect(url_for('index'))
        except Exception as e:
            flash(f'Ошибка при добавлении партнера: {str(e)}', 'error')
    
    return render_template('add_partner.html')

@app.route('/edit_partner/<int:id>', methods=['GET', 'POST'])
def edit_partner(id):
    partner = Partner.query.get_or_404(id)
    
    if request.method == 'POST':
        try:
            partner.name = request.form['name']
            partner.partner_type = request.form['type']
            partner.director = request.form['director']
            partner.phone = request.form['phone']
            partner.rating = int(request.form['rating'])
            partner.total_sales = float(request.form['total_sales'] or 0)
            partner.update_discount()
            
            db.session.commit()
            flash('Данные партнера обновлены!', 'success')
            return redirect(url_for('index'))
        except Exception as e:
            flash(f'Ошибка при обновлении: {str(e)}', 'error')
    
    return render_template('edit_partner.html', partner=partner)

@app.route('/delete_partner/<int:id>', methods=['POST'])
def delete_partner(id):
    partner = Partner.query.get_or_404(id)
    db.session.delete(partner)
    db.session.commit()
    flash('Партнер удален!', 'success')
    return redirect(url_for('index'))

@app.route('/partner/<int:id>')
def partner_detail(id):
    partner = Partner.query.get_or_404(id)
    return render_template('partner_detail.html', partner=partner)

@app.route('/update_sales/<int:id>', methods=['POST'])
def update_sales(id):
    partner = Partner.query.get_or_404(id)
    try:
        sales_to_add = float(request.form['sales_to_add'])
        partner.total_sales += sales_to_add
        partner.update_discount()
        db.session.commit()
        flash(f'Продажи обновлены. Новая скидка: {partner.discount}%', 'success')
    except ValueError:
        flash('Неверная сумма продаж', 'error')
    
    return redirect(url_for('partner_detail', id=id))

if __name__ == '__main__':
    app.run(debug=True)