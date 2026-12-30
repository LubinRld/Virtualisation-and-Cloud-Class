FROM python:latest

COPY requirements.txt .

RUN pip install -r requirements.txt 

COPY main.py .

CMD [ "main.py" ]

ENTRYPOINT [ "python3" ]