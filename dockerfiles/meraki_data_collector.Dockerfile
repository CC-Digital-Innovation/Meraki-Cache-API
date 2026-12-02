# Builder stage.
FROM python:3.15.2-alpine3.24 AS builder

WORKDIR /app

# Set environment variables to reduce writing to disk and improve performance.
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# Upgrade pip and install requirements.
COPY requirements_meraki_data_collector.txt .
RUN python -m pip install pip==26.3 && \
    python -m pip install --no-cache-dir -r requirements_meraki_data_collector.txt


# Runtime stage.
FROM python:3.15.2-alpine3.24 AS runtime

LABEL org.opencontainers.image.authors="Anthony Farina"

WORKDIR /app

# Patch alpine packages.
RUN apk update && apk upgrade --no-cache

# Set environment variables to reduce writing to disk and improve performance.
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# Copy app's dependencies.
COPY --from=builder /usr/local/lib/python3.15/site-packages /usr/local/lib/python3.15/site-packages

# Remove pip from the runtime image to reduce size and vulnerabilities.
RUN rm -rf /usr/local/lib/python3.15/site-packages/pip

# Let Python know where the app's dependencies are located.
ENV PYTHONPATH="/usr/local/lib/python3.15/site-packages"

# Copy source code.
COPY src/meraki_data_collector.py .
COPY src/cache_interface.py .

# Set non-root user and group to run the app.
RUN addgroup -S -g 10015 app_group && \
    adduser -S -u 10014 -G app_group app_user
USER app_user:app_group

# Set the entry for the container to run the app.
ENTRYPOINT ["python", "meraki_data_collector.py"]