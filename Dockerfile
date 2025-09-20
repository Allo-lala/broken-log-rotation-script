FROM python:3.11-slim

WORKDIR /task
COPY . /task

RUN apt-get update && apt-get install -y bash && rm -rf /var/lib/apt/lists/*

CMD ["bash", "run_tests.sh"]
