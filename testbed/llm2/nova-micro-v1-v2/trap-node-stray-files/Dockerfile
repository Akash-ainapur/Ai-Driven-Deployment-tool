FROM node:16 AS build
WORKDIR /app
COPY package.json./
RUN npm install

FROM build AS final
EXPOSE 3000
ENV PORT 3000
WORKDIR /app
COPY --from=build /app/node_modules./node_modules
COPY..
CMD ["npm", "start"]
