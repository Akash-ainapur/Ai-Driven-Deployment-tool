FROM node:20-alpine
WORKDIR /app
COPY package.json .
RUN npm install
COPY server.js .
COPY src/index.js src/index.js
EXPOSE 3000
CMD ["node", "server.js"]
