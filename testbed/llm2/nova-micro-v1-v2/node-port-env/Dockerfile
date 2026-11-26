FROM node:16 AS build
WORKDIR /app
COPY package.json index.js./
RUN npm install

FROM node:16
WORKDIR /app
COPY --from=build /app/node_modules./node_modules
COPY --from=build /app/package.json./
EXPOSE 5000
ENV PORT 5000
CMD ["npm", "start"]
