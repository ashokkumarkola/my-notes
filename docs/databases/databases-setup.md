---
tags:
  - guide
  - databases
  - postgresql
---

# Databases Setup

PostgreSQL, pgAdmin, Redis, MongoDB, DBeaver, Flyway.

## PostgreSQL

```bash
sudo apt install -y postgresql postgresql-contrib    # server + psql client
sudo systemctl enable --now postgresql
sudo -u postgres psql -c "ALTER USER postgres WITH PASSWORD 'postgres';"
```

Users, databases, connect: [PostgreSQL cheat sheet](postgresql/cheat-sheet.md).

## pgAdmin 4

```bash
curl -fsS https://www.pgadmin.org/static/packages_pgadmin_org.pub \
  | sudo gpg --dearmor --yes -o /etc/apt/keyrings/packages-pgadmin-org.gpg

sudo tee /etc/apt/sources.list.d/pgadmin4.sources > /dev/null <<EOF
Types: deb
URIs: https://ftp.postgresql.org/pub/pgadmin/pgadmin4/apt/$(. /etc/os-release && echo ${UBUNTU_CODENAME:-$VERSION_CODENAME})
Suites: pgadmin4
Components: main
Signed-By: /etc/apt/keyrings/packages-pgadmin-org.gpg
EOF

sudo apt update && sudo apt install -y pgadmin4    # desktop + web
```

## Redis

```bash
sudo apt install -y redis-server
sudo systemctl enable --now redis-server
```

## MongoDB (Docker)

Needs Docker: [Containers Setup](../devops/containers-setup.md).

```bash
docker run -d --name mongodb -p 27017:27017 -v mongo-data:/data/db mongo
docker exec -it mongodb mongosh
```

## DBeaver (optional)

GUI for PostgreSQL, MySQL, SQLite, MongoDB and more.

```bash
sudo snap install dbeaver-ce
```

## Flyway

```bash
cd /tmp
wget https://download.red-gate.com/maven/release/com/redgate/flyway/flyway-commandline/13.13.0/flyway-commandline-13.13.0-linux-x64.tar.gz
tar -xzf flyway-commandline-13.13.0-linux-x64.tar.gz
sudo mv flyway-13.13.0 /opt/flyway
sudo ln -s /opt/flyway/flyway /usr/local/bin/flyway
```

## Verify

```bash
psql --version
systemctl is-active postgresql redis-server
redis-cli ping                # PONG
flyway -v
```
