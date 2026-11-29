FROM python:3.12-slim
WORKDIR /tests
COPY . /tests/
RUN pip install --no-cache-dir Pillow==11.0.0 \
 && pip install --no-cache-dir -r /tests/requirements.txt \
 && mkdir -p /app \
 && chmod -R go-rwx /tests
CMD ["sh", "/tests/test.sh"]
