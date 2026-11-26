FROM node:18 AS build
WORKDIR /app
COPY package.json vite.config.js./
RUN npm install
COPY..
RUN npm run build

FROM nginx:alpine
COPY --from=build /app/dist /usr/share/nginx/html
EXPOSE 3000
ENV PORT 3000
CMD ["nginx", "-g", "daemon off;"]
