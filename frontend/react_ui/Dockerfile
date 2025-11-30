# Build stage
FROM node:18-alpine AS builder
WORKDIR /app
COPY package.json package-lock.json* ./
COPY index.html ./
COPY src ./src
COPY tailwind.config.js postcss.config.js ./
RUN npm install
RUN npm run build || true

# Serve stage
FROM nginx:stable-alpine
COPY --from=builder /app/dist /usr/share/nginx/html
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
