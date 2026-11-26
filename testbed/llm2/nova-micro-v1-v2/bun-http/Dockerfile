FROM node:16 AS build
WORKDIR /app
COPY package.json index.ts./
RUN npm install

FROM node:16
WORKDIR /app
COPY --from=build /app/package.json./
COPY --from=build /app/index.ts./
EXPOSE 3000
ENV PORT 3000
CMD ["npm", "start"]
