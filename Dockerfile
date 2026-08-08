# # FROM python:3.9-slim

# # ENV PYTHONDONTWRITEBYTECODE=1
# # ENV PYTHONUNBUFFERED=1
# # ENV PYTHONPATH=/app/Backend

# # WORKDIR /app          # 👈 FIX: set working dir inside Backend

# # RUN apt-get update && apt-get install -y \
# #         build-essential libpq-dev && \
# #         rm -rf /var/lib/apt/lists/*

# # COPY requirements.txt .
# # RUN pip install --upgrade pip && pip install -r requirements.txt

# # COPY . .

# # EXPOSE 8000

# # CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]

# # Use a lightweight official Python image
# FROM python:3.9-slim

# # Prevent Python from writing .pyc files and buffering stdout/stderr
# ENV PYTHONDONTWRITEBYTECODE=1
# ENV PYTHONUNBUFFERED=1

# # Set working directory inside the container
# WORKDIR /app

# # Install system dependencies required for PostgreSQL and building Python packages
# RUN apt-get update && apt-get install -y \
#     build-essential \
#     libpq-dev \
#     && rm -rf /var/lib/apt/lists/*

# # Copy only requirements file first (for better Docker caching)
# COPY ./Backend/requirements.txt /app/requirements.txt

# # Install Python dependencies
# RUN pip install --upgrade pip && pip install -r /app/requirements.txt

# # Copy the entire Backend directory into /app/Backend inside the container
# COPY ./Backend /app/Backend

# # Expose FastAPI’s default port
# EXPOSE 8000

# # Default command to run the FastAPI app using Uvicorn
# CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]

# Use a lightweight official Python image
# FROM python:3.9-slim

# # Disable .pyc files and enable unbuffered output
# ENV PYTHONDONTWRITEBYTECODE=1
# ENV PYTHONUNBUFFERED=1

# # Set the working directory inside the container
# WORKDIR /app

# # Install system dependencies (for psycopg2, etc.)
# RUN apt-get update && apt-get install -y \
#     build-essential \
#     libpq-dev \
#     && rm -rf /var/lib/apt/lists/*

# # Copy requirements first (for better layer caching)
# COPY ./Backend/requirements.txt /app/requirements.txt

# # Install Python dependencies
# RUN pip install --upgrade pip && pip install -r /app/requirements.txt

# # Copy entire project (all code including school_management_system/)
# COPY ./Backend /app/Backend

# # Expose FastAPI port
# EXPOSE 8000

# # ✅ IMPORTANT: run uvicorn from correct module path
# CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]

FROM python:3.9-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set the working directory inside the container
WORKDIR /app

# Install system dependencies (for psycopg2 etc.)
RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first
COPY ./Backend/requirements.txt /app/requirements.txt
RUN pip install --upgrade pip && pip install -r /app/requirements.txt

# Copy project files
COPY ./Backend /app/Backend

# Add to PYTHONPATH so "Backend.app" is importable
ENV PYTHONPATH=/app

EXPOSE 8000

# ✅ Correct import path for your structure
CMD ["uvicorn", "Backend.app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]

# FROM python:3.9-slim

# ENV PYTHONDONTWRITEBYTECODE=1
# ENV PYTHONUNBUFFERED=1

# WORKDIR /app

# RUN apt-get update && apt-get install -y \
#     build-essential \
#     libpq-dev \
#     && rm -rf /var/lib/apt/lists/*

# COPY requirements.txt /app/requirements.txt
# RUN pip install --upgrade pip && pip install -r /app/requirements.txt

# # Copy all Backend contents
# COPY . /app

# ENV PYTHONPATH=/app

# EXPOSE 8000

# CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]


