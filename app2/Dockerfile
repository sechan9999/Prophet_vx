FROM python:3.11-slim

# Set workdir
WORKDIR /app

# Copy files
COPY . /app

# Install 'uv' package manager if you plan to use it in container.
# For portability we install requirements with pip, but you can replace with uv commands locally.
RUN pip install --no-cache-dir uv && \
    uv pip install --system -r requirements.txt || \
    pip install --no-cache-dir -r requirements.txt

# Expose port
EXPOSE 8000

# Run Uvicorn
CMD ["uv", "run", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
