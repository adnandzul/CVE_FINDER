# Dockerfile for CVE_FINDER
# Uses a slim Python image, installs system deps (nmap) and project requirements,
# and runs the FastAPI wrapper (api.py) with uvicorn.

FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1
WORKDIR /app

# Install system packages (nmap needed by python-nmap)
# Keep the list small to reduce image size.
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
    ca-certificates \
    wget \
    gnupg \
    nmap \
    && rm -rf /var/lib/apt/lists/*

# Copy only requirements first to leverage Docker cache
COPY requirements.txt .

# Upgrade pip and install Python dependencies
RUN python -m pip install --upgrade pip setuptools wheel \
    && pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . /app

# Expose FastAPI port
EXPOSE 8000

# Default environment variables (can be overridden at runtime)
ENV ALLOWED_ORIGINS='*'

# Command to run the FastAPI app using uvicorn
CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
