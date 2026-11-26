FROM node:18 AS build
WORKDIR /app
COPY package.json./
RUN npm install
COPY..
RUN npm run build

FROM nginx:alpine
COPY --from=build /app/public.html /usr/share/nginx/html/index.html
COPY --from=build /app/next.config.js /usr/share/nginx/html/next.config.js
EXPOSE 3000
ENV PORT 3000
CMD ["sh", "-c", "npm start"]
