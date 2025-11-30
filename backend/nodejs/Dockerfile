FROM node:18-alpine
WORKDIR /app
COPY package.json /app/
RUN npm install --production
COPY index.js /app/
EXPOSE 3000
CMD ["node", "index.js"]
