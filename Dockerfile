FROM alpine:latest

RUN apk add --update hugo

WORKDIR /opt/app/

COPY . .

EXPOSE 1313

CMD ["hugo", "server", "--bind=0.0.0.0", "--baseURL=http://localhost:1313/"]
