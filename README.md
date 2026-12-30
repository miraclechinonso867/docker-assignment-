# Love Calculator

A web application built with Flask that generates compatibility percentages from two names. Redis handles the storage of calculation history, while Docker Compose coordinates the application and database containers.

## Project Directory

```text
docker-assignment/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── compose.yaml
├── README.md
│
└── screenshots/
    ├── application-build.png
    ├── docker-compose.png
    ├── docker-images.png
    ├── docker-network.png
    ├── docker-volume.png
    └── dockerhub-repository.png
```

## Prerequisites

Before running the project, ensure the following are installed:

- Docker Engine
- Docker Compose plugin

## Running the Project

### Step 1: Build the image and launch the services

```bash
docker compose up -d --build
```

### Step 2: Access the application

Open the following address in your browser:

```text
http://localhost:5000
```

### Step 3: Verify the running containers and images

```bash
docker compose ps
docker compose images
```

### Step 4: Shut down the services

```bash
docker compose down
```

To remove the persistent volume and its stored data as well:

```bash
docker compose down -v
```

## Storage and Network Setup

### Persistent Storage

Redis uses a named volume called `redis-data`, mounted at `/data`. This allows calculation history to remain stored even when the Redis container is recreated, as long as the volume is not deleted.

### Container Networking

The project uses a custom bridge network named `love-network`. The Flask application and Redis service are connected through this network. The application reaches Redis through its service hostname, `redis`.

## Services Defined in Docker Compose

The Compose configuration contains two services:

| Service | Purpose |
|---|---|
| `web` | Runs the Flask-based Love Calculator application. |
| `redis` | Stores the application's calculation history. |

## Docker Hub Image

The application image is publicly available on Docker Hub:

[Docker Hub Repository](https://hub.docker.com/r/udejimba5/love-calculator)

## Project Screenshots

The screenshots folder contains visual records of the project setup and execution:

1. application-build.png
2. docker-compose.png
3. docker-images.png
4. docker-network.png
5. docker-volumes.png
6. dockerhub-repository.png