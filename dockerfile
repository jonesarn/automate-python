FROM python:3.13-slim

WORKDIR /app

COPY . .

RUN pip install --no-cache-dir netmiko

CMD ["python", "main.py","interface_status.py","config_backup.py"]