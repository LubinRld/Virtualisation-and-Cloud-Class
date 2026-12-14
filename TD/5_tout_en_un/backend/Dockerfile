FROM alpine:latest
RUN apk add python3 py3-flask py3-flask-cors

COPY server.py .

EXPOSE 5000

CMD ["flask", "--app", "server.py", "run", "--host=0.0.0.0"]


