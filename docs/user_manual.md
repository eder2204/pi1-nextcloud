# Manual de usuario de Nextcloud

Acceso: http://nextcloud.asirzone.es:8080

## Uso básico

1. **Iniciar sesión** con el usuario y la contraseña.
2. **Crear carpetas:** Archivos → + Nuevo → Nueva carpeta.
3. **Subir archivos:** + Nuevo → Subir archivo, o arrastrarlos a la ventana.
4. **Compartir:** icono de compartir del archivo → con otro usuario o con un enlace público.
5. **Crear usuarios** (solo el administrador): avatar → Cuentas → Nueva cuenta.

## Resolución de problemas

| Problema | Causa | Solución |
|---|---|---|
| «Acceso mediante un dominio no confiable» | El nombre no está en trusted_domains | Añadirlo con occ (ver abajo) |
| Deja de funcionar el acceso por IP | Se sobrescribió una posición ocupada de trusted_domains | Consultar la lista y usar una posición libre |
| Uptime Kuma marca Nextcloud como caído | El monitor usa https y Nextcloud sirve por http:8080 | Poner la URL con http:// |
| Error de conexión a la base de datos | nextcloud-db parado o contraseñas del .env distintas | Revisar `docker compose logs db` y el `.env` |
| «En modo de mantenimiento» | Se quedó activado tras una copia | `occ maintenance:mode --off` |

### Dominios de confianza

```bash
docker exec -u www-data nextcloud-app php occ config:system:get trusted_domains
docker exec -u www-data nextcloud-app php occ config:system:set trusted_domains 3 --value=nuevo.dominio.es
```

### Salir del modo mantenimiento

```bash
docker exec -u www-data nextcloud-app php occ maintenance:mode --off
```

Ver también: [Despliegue](deployment.md) · [Arquitectura](architecture.md)
