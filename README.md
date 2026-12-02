# Docker Containerized Development Environment

A reproducible Python development environment built with Docker. The project provides a standardized containerized workspace for running applications and automated tests without requiring project dependencies to be installed directly on the host machine.

## Overview

This project demonstrates a containerized development environment designed to simplify Python application execution and testing.

A custom Docker image packages the Python runtime, project dependencies and application files. Docker bind mounts allow source code and data to be accessed directly from the host machine, enabling development without rebuilding the image after every source modification.

The example application processes embedded device telemetry data from a CSV file and calculates the average temperature across collected records.

## Architecture

```text
docker-containerized-development-environment/
│
├── app/
│   ├── __init__.py
│   └── main.py
│
├── data/
│   └── telemetry.csv
│
├── tests/
│   └── test_main.py
│
├── .dockerignore
├── Dockerfile
├── requirements.txt
└── pyproject.toml
```

### Application Components

- **app/**: Contains the telemetry processing application.
- **data/**: Stores the telemetry dataset in CSV format.
- **tests/**: Contains automated tests using pytest.
- **Dockerfile**: Defines the custom development environment image.
- **requirements.txt**: Specifies Python dependencies.
- **pyproject.toml**: Configures pytest test discovery and Python import paths.
- **.dockerignore**: Excludes unnecessary files from the Docker build context.

## Technologies

- Python 3.12
- Docker
- Dockerfile
- pytest
- CSV

## Docker Implementation

The development environment is built using the official `python:3.12-slim` base image.

The Dockerfile:

- Defines `/workspace` as the working directory.
- Installs project dependencies.
- Copies application files into the image.
- Configures unbuffered Python output.
- Defines the default application execution command.

### Build the Image

```bash
docker build -t telemetry-dev:1.0 .
```

### Run the Application

```bash
docker run --rm telemetry-dev:1.0
```

Expected output:

```text
Embedded Telemetry Analyzer
---------------------------
Records processed: 5
Average temperature: 25.30 °C
```

### Run with a Bind Mount

To access source code directly from the host machine:

```bash
docker run --rm \
  --name telemetry-dev \
  -v "$PWD:/workspace" \
  telemetry-dev:1.0
```

The bind mount synchronizes access to the project directory, allowing modifications made on the host to be immediately available inside the container.

This eliminates the need to rebuild the image after every source code modification.

### Run Automated Tests

```bash
docker run --rm \
  -v "$PWD:/workspace" \
  telemetry-dev:1.0 \
  pytest -v
```

## Docker Concepts

The implementation covers the following Docker concepts:

- Custom image creation and container execution.
- Dockerfile instructions (`FROM`, `WORKDIR`, `COPY`, `RUN`, `ENV` and `CMD`).
- Docker build context and `.dockerignore`.
- Image layers and build cache.
- Bind mounts and host-container filesystem integration.
- Container lifecycle management.
- Dependency installation and environment configuration.
- Executing applications and automated tests inside containers.

