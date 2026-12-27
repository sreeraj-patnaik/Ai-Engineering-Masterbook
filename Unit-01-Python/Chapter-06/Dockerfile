FROM python:3.12-slim
WORKDIR /app
COPY src/gaibook /app/gaibook
COPY Unit-01-Python/Chapter-04/sample.txt /app/sample.txt
CMD ["python", "-m", "gaibook.foundations.export", "sample.txt", "/tmp/out.json"]
