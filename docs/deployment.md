# Guía de despliegue de Nextcloud

Despliegue de Nextcloud con PostgreSQL mediante Docker Compose en un servidor Debian 13.

## 1. Requisitos previos

- Servidor Debian 13 con acceso SSH y un usuario con sudo.
- Registro DNS de tipo A: `nextcloud.asirzone.es` → `51.83.159.50`.
- Conexión a Internet para descargar las imágenes.

```bash
nslookup nextcloud.asirzone.es
```

## 2. Instalación de Docker

```bash
sudo apt update
sudo apt install -y ca-certificates curl
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/debian/gpg -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc
echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/debian $(. /etc/os-release && echo "$VERSION_CODENAME") stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
sudo apt update
sudo apt install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
sudo usermod -aG docker $USER
```

Cerrar sesión, volver a entrar y comprobar:

```bash
docker --version
docker compose version
```

## 3. Variables de entorno

Copiar la carpeta `nextcloud/` del repositorio al servidor y crear el `.env` a partir de la plantilla:

```bash
mkdir -p ~/stacks/nextcloud
cd ~/stacks/nextcloud
cp .env.example .env
nano .env        # poner contraseñas reales
chmod 600 .env
```

> El fichero `.env` nunca se sube al repositorio (está en `.gitignore`).

## 4. Arranque

```bash
docker compose config --quiet && echo "YAML correcto"
docker compose up -d
docker compose ps
```

Los dos contenedores deben aparecer en estado `Up`. Solo `nextcloud-app` publica un puerto (8080).

Acceso: http://nextcloud.asirzone.es:8080

## 5. Copias de seguridad

```bash
mkdir -p ~/backups
docker exec -u www-data nextcloud-app php occ maintenance:mode --on
docker exec nextcloud-db pg_dump -U nextcloud nextcloud > ~/backups/nextcloud-db-$(date +%F).sql
docker run --rm -v nextcloud_nextcloud_data:/data -v ~/backups:/backup alpine tar czf /backup/nextcloud-data-$(date +%F).tar.gz -C /data .
docker exec -u www-data nextcloud-app php occ maintenance:mode --off
ls -lh ~/backups
```

Ver también: [Arquitectura](architecture.md) · [Manual de usuario](user_manual.md)
