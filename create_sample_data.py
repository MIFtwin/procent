from app import app, db
from models import Partner
from datetime import datetime

def create_sample_data():
    with app.app_context():
        db.drop_all()
        db.create_all()
        
        sample_partners = [
            {
                'name': 'ООО "ТехноПром"',
                'partner_type': 'Поставщик',
                'director': 'Иванов И.И.',
                'phone': '+7 223 322 22 32',
                'rating': 10,
                'total_sales': 350000
            },
            {
                'name': 'ИП Петров',
                'partner_type': 'Дистрибьютор',
                'director': 'Петров П.П.',
                'phone': '+7 223 322 22 33',
                'rating': 8,
                'total_sales': 75000
            },
            {
                'name': 'ЗАО "ТоргСервис"',
                'partner_type': 'Партнер',
                'director': 'Сидоров С.С.',
                'phone': '+7 223 322 22 34',
                'rating': 9,
                'total_sales': 25000
            },
            {
                'name': 'ООО "БизнесКонсалт"',
                'partner_type': 'Консультант',
                'director': 'Кузнецов К.К.',
                'phone': '+7 223 322 22 35',
                'rating': 7,
                'total_sales': 8000
            }
        ]
        
        for data in sample_partners:
            partner = Partner(
                name=data['name'],
                partner_type=data['partner_type'],
                director=data['director'],
                phone=data['phone'],
                rating=data['rating'],
                total_sales=data['total_sales']
            )
            partner.update_discount()
            db.session.add(partner)
        
        db.session.commit()
        print("Тестовые данные успешно добавлены!")

if __name__ == '__main__':
    create_sample_data()