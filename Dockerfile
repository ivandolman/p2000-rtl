FROM python:3.9-slim

# Install system dependencies
# rtl-sdr: for rtl_fm to control the hardware
# multimon-ng: for decoding the FLEX protocol
RUN apt-get update && apt-get install -y \
    rtl-sdr \
    multimon-ng \
    libusb-1.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

WORKDIR /app

# Copy application definition
COPY pyproject.toml README.md .

# Install dependencies using uv
# --system installs into the system python environment, avoiding the need for a venv in the container
RUN uv pip install --system .

# Copy application code
COPY . .

# Expose the Flask web server port
EXPOSE 8090

# Environment variable for unbuffered output
ENV PYTHONUNBUFFERED=1

# Command to run the application
CMD ["python", "run.py"]
