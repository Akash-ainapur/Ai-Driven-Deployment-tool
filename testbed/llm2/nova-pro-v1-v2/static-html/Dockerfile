FROM nginx:alpine AS build

COPY index.html /usr/share/nginx/html/index.html

EXPOSE 80

ENV PORT 80

FROM build

CMD ["nginx", "-g", "daemon off;"]
