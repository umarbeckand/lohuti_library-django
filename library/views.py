from django.shortcuts import render
from .models import Book, News


def home(request):
    context = {
        'title': 'Главная',
        'stats': {
            'books': '2.5M+',
            'readers': '50K+',
            'years': 91,
            'visits': '800+'
        },
        'announcements': [
            {
                'title': 'Конкурс "Лучший читатель"',
                'date': '20 февраля 2026',
                'desc': 'Библиотека объявляет конкурс с ценными призами!'
            },
            {
                'title': 'Новое поступление книг',
                'date': '18 февраля 2026',
                'desc': 'В фонд поступило более 500 новых изданий'
            },
            {
                'title': 'Вечер поэзии',
                'date': '25 февраля 2026',
                'desc': 'Творческий вечер с известными поэтами'
            }
        ]
    }
    return render(request, 'library/home.html', context)


def about(request):
    context = {
        'title': 'О библиотеке',
        'history': 'Библиотека имени Абулькасима Лахути была основана в 1935 году. За почти 90 лет она прошла путь от небольшого книгохранилища до одного из крупнейших культурных центров республики.',
        'mission': 'Сохранение и популяризация культурного наследия таджикского народа, обеспечение свободного доступа к знаниям для всех.',
    }
    return render(request, 'library/about.html', context)


def news(request):
    context = {
        'title': 'Новости',
        'news_list': [
            {
                'title': 'Презентация новой книги',
                'date': '17 февраля 2026',
                'category': 'Мероприятия',
                'excerpt': 'В библиотеке состоялась презентация уникального издания о таджикской культуре...'
            },
            {
                'title': 'Встреча с молодыми писателями',
                'date': '15 февраля 2026',
                'category': 'Культура',
                'excerpt': 'Творческая встреча в рамках программы поддержки молодых талантов...'
            },
            {
                'title': 'Открытие нового читального зала',
                'date': '12 февраля 2026',
                'category': 'Новости',
                'excerpt': 'Современный читальный зал с новейшим оборудованием...'
            },
            {
                'title': 'Международный книгообмен',
                'date': '10 февраля 2026',
                'category': 'Сотрудничество',
                'excerpt': 'Подписано соглашение с ведущими библиотеками мира...'
            }
        ]
    }
    return render(request, 'library/news.html', context)


def catalog(request):
    context = {
        'title': 'Каталог',
        'categories': [
            {'name': 'Художественная литература', 'count': 45000},
            {'name': 'Научная литература', 'count': 32000},
            {'name': 'История', 'count': 18000},
            {'name': 'Философия', 'count': 12000},
            {'name': 'Искусство', 'count': 15000},
            {'name': 'Техника', 'count': 22000},
        ],
        'books': [
            {'title': 'Шахнаме', 'author': 'Фирдоуси', 'year': '1010'},
            {'title': 'Гулистон', 'author': 'Саади', 'year': '1258'},
            {'title': 'Канон врачебной науки', 'author': 'Ибни Сино', 'year': '1025'},
            {'title': 'Рубаи', 'author': 'Омар Хайям', 'year': 'XII в.'},
        ]
    }
    return render(request, 'library/catalog.html', context)


def services(request):
    context = {
        'title': 'Услуги',
        'services': [
            {'title': 'Абонемент', 'desc': 'Возможность брать книги на дом сроком до 30 дней', 'icon': 'book'},
            {'title': 'Читальный зал', 'desc': 'Комфортные условия для работы с книгами', 'icon': 'chair'},
            {'title': 'Электронные ресурсы', 'desc': 'Доступ к электронным базам данных', 'icon': 'laptop'},
            {'title': 'Межбиблиотечный абонемент', 'desc': 'Заказ книг из других библиотек', 'icon': 'truck'},
            {'title': 'Библиографические услуги', 'desc': 'Составление списков литературы', 'icon': 'list'},
            {'title': 'Экскурсии', 'desc': 'Обзорные экскурсии по библиотеке', 'icon': 'map'},
        ]
    }
    return render(request, 'library/services.html', context)


def contact(request):
    context = {
        'title': 'Контакты',
        'address': 'г. Душанбе, пр. Исмоили Сомони, ул. Лохути 15',
        'phone': '+992 (37) 221-XX-XX',
        'email': 'info@lohuti-library.tj',
        'hours': [
            {'day': 'Понедельник - Пятница', 'time': '9:00 - 18:00'},
            {'day': 'Суббота', 'time': '10:00 - 16:00'},
            {'day': 'Воскресенье', 'time': 'Выходной'},
        ]
    }
    return render(request, 'library/contact.html', context)


def catalog(request):
    books = Book.objects.all()
    return render(request, 'catalog.html', {'books': books})
