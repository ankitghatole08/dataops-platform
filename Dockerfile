# Base image
FROM python:3.10

# Set working directory
WORKDIR /app

# Copy project
COPY . /app

# Install dependencies
RUN pip install --upgrade pip
RUN pip install -r requirements.txt
RUN pip install streamlit pandas sqlalchemy psycopg2-binary

# Default command
CMD ["python", "-m", "app.main"]