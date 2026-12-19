# Arquitectura de Nextcloud en el VPS sauron

### 2.4.2. Vista general

```mermaid
flowchart LR
    U["Navegador del usuario"] -->|"Consulta DNS"| D["Nominalia<br/>nextcloud.asirzone.es"]
    D -->|"51.83.159.50"| U
    U -->|"HTTPS · puerto 443"| NPM

    subgraph VPS["VPS sauron (Debian 13 + Docker)"]
        NPM["Nginx Proxy Manager<br/>Let's Encrypt"] -->|"red proxy"| N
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
    participant NPM as Nginx Proxy Manager
    participant N as Nextcloud
    participant P as PostgreSQL

    U->>B: Abre https://nextcloud.asirzone.es
    B->>D: Solicita la IP de nextcloud.asirzone.es
    D-->>B: 51.83.159.50
    B->>NPM: GET / por HTTPS (puerto 443)
    NPM->>N: Reenvía la petición por la red proxy
    N->>P: Consulta por nextcloud-net (puerto 5432)
    P-->>N: Resultado de la consulta
    N-->>NPM: Respuesta HTTP
    NPM-->>B: Respuesta HTTPS (certificado Let's Encrypt)
    B-->>U: Muestra la página de Nextcloud
```

### 2.4.4. Servicios del VPS relacionados

```mermaid
flowchart TB
    I((Internet))
    GH["GitHub Actions"]

    subgraph VPS["VPS sauron"]
        NPM["Nginx Proxy Manager"]
        NC["nextcloud-app"]
        BS["bookstack"]
        NCDB[("nextcloud-db")]
        BSDB[("bookstack-db")]

        NPM -->|"red proxy"| NC
        NPM -->|"red proxy"| BS
        NC -->|"nextcloud-net"| NCDB
        BS -->|"bookstack-net"| BSDB
    end

    I -->|"HTTPS · puerto 443"| NPM
    GH -->|"API REST + token (HTTPS)"| NPM
```
