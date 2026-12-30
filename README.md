Love Calculator

Application Description

The Love Calculator is a Flask-based web application that accepts two names and generates a compatibility percentage. Redis is used to store the history of calculations.

Building and Running the Application

Build the application image and start the services using:

docker compose up -d --build

Access the application at:

http://localhost:5000

To stop the application, run:

docker compose down

Docker Volume

A named Docker volume, redis-data, is mounted at /data in the Redis container. It provides persistent storage for Redis data, allowing calculation history to remain available when the container is stopped or recreated.

Container Communication

The application uses a custom bridge network named love-network. Both the web and Redis containers are connected to this network. The web container communicates with Redis using the service name redis as its hostname.

Starting the Application Using Docker Compose

The compose.yaml file defines two services:

web: Builds and runs the Flask application.
redis: Runs the Redis database used to store calculation history.

Start both services using:

docker compose up -d

Check their status using:

docker compose ps

Docker Hub Repository
https://hub.docker.com/r/udejimba5/love-calculator⁠

