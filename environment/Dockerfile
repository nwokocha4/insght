FROM python:3.12-slim
WORKDIR /app
RUN pip install --no-cache-dir Pillow==11.0.0
COPY data /app/data
RUN tar -xf /app/data/reference/kga/images.tar -C /app/data/reference/kga \
 && rm /app/data/reference/kga/images.tar \
 && mkdir -p /app/output
# The agent writes /app/solve.py at run time, so the image must not exec it on
# start: keep the container alive and let the harness exec into it.
CMD ["sleep", "infinity"]
