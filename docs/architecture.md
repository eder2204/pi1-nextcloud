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
