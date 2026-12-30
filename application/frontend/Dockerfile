FROM nginx:latest

COPY index.html  style.css app.js /usr/share/nginx/html/

RUN printf '#!/bin/sh\necho "window.API_URL = \\"${API_URL}\\";" > /usr/share/nginx/html/env.js\n' > /docker-entrypoint.d/40-env.sh \
    && chmod +x /docker-entrypoint.d/40-env.sh
    
EXPOSE 80

