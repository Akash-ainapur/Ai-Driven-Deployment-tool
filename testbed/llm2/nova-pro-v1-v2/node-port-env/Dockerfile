FROM node:14-slim
WORKDIR /app
COPY package.json.
RUN npm install
COPY index.js.
ENV PORT 5000
EXPOSE 5000
CMD ["npm", "start"]
