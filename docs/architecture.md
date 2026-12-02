flowchart LR
    U[Navegador del usuario] -->|consulta DNS| D[Nominalia<br/>nextcloud.asirzone.es]
    D -->|51.83.159.50| U
    U -->|HTTP :8080| N
    subgraph VPS["VPS sauron (Debian 13 + Docker)"]
        N[nextcloud-app<br/>nextcloud:latest] -->|red nextcloud-net :5432| P[(nextcloud-db<br/>postgres:16-alpine)]
        N --- V1[(volumen nextcloud_data)]
        P --- V2[(volumen db_data)]
    end
