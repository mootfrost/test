docker-compose up -d --build
docker-compose run --rm web python manage.py migrate
docker-compose run --rm web python manage.py import_data
docker-compose run --rm web python manage.py createsuperuser


http://localhost:8000/admin/