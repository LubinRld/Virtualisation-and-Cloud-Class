FROM debian:latest
RUN apt update && apt install -y bash htop vim net-tools 
RUN useradd nonroot
USER nonroot
ENV OWNER Lubin
CMD ["sleep", "3600"]