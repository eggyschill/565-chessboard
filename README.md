# CSCI 565 Midterm extended to Final - Chess (board)

Single player chess board made with Django and Bootstrap. You can join, create an account / log in,
move pieces around legally and be unable to move non-legally, as well as a continual saved game state for whenever you explore the site.


## Running it

    pip install -r requirements.txt
    python manage.py migrate
    python manage.py runserver

Then go to http://127.0.0.1:8000


## Deploying

    sudo docker build -t chessboard .
    sudo docker run -d --name chess --restart always -p 80:8080 -e SECRET_KEY="$(openssl rand -hex 32)" chessboard
    
