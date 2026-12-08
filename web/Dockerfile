# Byggkontekst: repo-roten
FROM node:22-alpine AS build
WORKDIR /src/web
COPY web/package.json web/package-lock.json ./
RUN npm ci
COPY web/ ./
COPY data/seed /src/data/seed
RUN npm run build

FROM nginx:1.27-alpine
COPY infra/nginx/default.conf /etc/nginx/conf.d/default.conf
COPY infra/nginx/headers.conf infra/nginx/csp-app.conf infra/nginx/proxy.conf /etc/nginx/barbarossa/
COPY --from=build /src/web/dist /usr/share/nginx/html
EXPOSE 80
