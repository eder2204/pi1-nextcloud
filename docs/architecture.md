# Arquitectura de Nextcloud en el VPS sauron
```mermaid
flowchart LR
    U["Navegador del usuario"] -->|"Consulta DNS"| D["Nominalia<br/>nextcloud.asirzone.es"]
    D -->|"51.83.159.50"| U
    U -->|"HTTP · puerto 8080"| N

    subgraph VPS["VPS sauron (Debian 13 + Docker)"]
        N["nextcloud-app<br/>nextcloud:latest"] -->|"nextcloud-net · puerto 5432"| P[("nextcloud-db<br/>postgres:16-alpine")]
        N --- V1[("volumen nextcloud_data")]
        P --- V2[("volumen db_data")]
    end
```
### 2.4.3. Secuencia de una petición

```mermaid
sequenceDiagram
    actor U as Usuario
    participant B as Navegador
    participant D as DNS (Nominalia)
    participant N as Nextcloud
    participant P as PostgreSQL

    U->>B: Abre nextcloud.asirzone.es:8080
    B->>D: Solicita la IP de nextcloud.asirzone.es
    D-->>B: 51.83.159.50
    B->>N: GET / por HTTP (puerto 8080 del VPS)
    N->>P: Consulta por nextcloud-net (puerto 5432)
    P-->>N: Resultado de la consulta
    N-->>B: Respuesta HTTP
    B-->>U: Muestra la página de Nextcloud
```

### 2.4.4. Servicios del VPS relacionados

```mermaid
flowchart TB
    I((Internet))

    subgraph VPS["VPS sauron"]
        NC["nextcloud-app"]
        NPM["Nginx Proxy Manager"]
        BS["bookstack"]
        NCDB[("nextcloud-db")]
        BSDB[("bookstack-db")]

        NPM -->|"Red proxy"| BS
        NC -->|"nextcloud-net"| NCDB
        BS -->|"bookstack-net"| BSDB
    end

    I -->|"HTTP · puerto 8080"| NC
    I -->|"HTTPS · puerto 443"| NPM
```
