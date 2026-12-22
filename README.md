# ebac-django-blog

Python 3.12. Use um ambiente virtual local.

Instale com `python -m pip install -r requirements.txt`. Para preparar o banco, execute `python manage.py migrate`. Inicie com `python manage.py runserver` e abra http://127.0.0.1:8000/. Use apenas em desenvolvimento. Para manter as sessões entre reinícios, defina DJANGO_SECRET_KEY no ambiente.

Execute os testes com `python -m pytest`.
