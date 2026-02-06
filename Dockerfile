FROM python:3.10-slim
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir -r requirements.txt
# Container provides dev environment, not running application
CMD ["/bin/bash"]