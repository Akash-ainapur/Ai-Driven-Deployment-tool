FROM node:16 AS build
WORKDIR /app
COPY package.json./
RUN npm install
COPY..
EXPOSE 3000
ENV PORT 3000

FROM node:16
WORKDIR /app
COPY --from=build /app/package.json./
COPY --from=build /app/node_modules./
COPY --from=build /app/server.js./
CMD ["npm", "start"]
