FROM node:18-alpine AS build
WORKDIR /app
COPY. /app
RUN npm install
RUN npm run build

FROM node:18-alpine
WORKDIR /app
COPY --from=build /app/dist /app/dist
EXPOSE 3000
CMD ["npm", "start"]
