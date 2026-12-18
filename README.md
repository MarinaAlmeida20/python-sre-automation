# Python SRE Automation

A Python-based SRE monitoring toolkit that performs CPU, memory and API health checks, helping identify operational issues through structured logging and exit codes.

## Features

- CPU usage monitoring using `psutil`.
- Container memory monitoring using cgroup v2 metrics.
- HTTP API health checks using `requests`.
- Configurable CPU and memory simulation through command-line arguments.
- Structured logging.
- Combined system health status.
- Automated unit tests using `unittest` and `unittest.mock`.
- Docker-based execution environment.

## Project Structure

```text
.
├── Dockerfile
├── api_health_check.py
├── cpu_check.py
├── hello.py
├── memory_check.py
├── system_health.py
├── tests/
│   ├── test_api_health_check.py
│   ├── test_cpu_check.py
│   └── test_memory_check.py
├── .gitignore
└── README.md
```

## Requirements

- Docker
- Docker image based on Python 3.13
- psutil
- requests

## Build the Docker Image

```bash
docker build -t python-sre-lab .
```

## Run the System Health Check

```bash
docker run --rm --memory=256m -v "$(pwd):/app" python-sre-lab python system_health.py
```

The script checks:

1. CPU usage.
2. Container memory usage.
3. API availability.

It then calculates an overall health status.

## Simulate CPU and Memory Usage

```bash
docker run --rm --memory=256m -v "$(pwd):/app" python-sre-lab python system_health.py --cpu 75 --memory 45
```

This example simulates elevated CPU usage and normal memory usage.

## Health Status and Exit Codes

| Exit Code | Status | Meaning |
|---|---|---|
| 0 | OK | All checks are healthy |
| 1 | WARNING | Elevated resource usage or HTTP error |
| 2 | CRITICAL | Critical resource usage or API connectivity failure |
| 3 | UNKNOWN | Memory metrics unavailable |

The overall health status follows this priority:

**CRITICAL > WARNING > UNKNOWN > OK**

## Run Automated Tests

```bash
docker run --rm -v "$(pwd):/app" python-sre-lab python -m unittest discover -s tests -v
```

The test suite covers CPU, memory and API health-check scenarios, including simulated HTTP errors and network failures.

## Technologies

- Python 3.13
- Docker
- psutil
- requests
- unittest
- Linux cgroup v2

## Purpose

This project demonstrates practical Python automation concepts relevant to Site Reliability Engineering, including resource monitoring, API health checks, error handling, structured logging, exit-code management and automated testing.
