---
tags:
  - guide
  - os
  - ubuntu
---

# Ubuntu Developer Setup

Fresh Ubuntu → full dev machine. Work top to bottom. Skip what you don't need.

This page only **installs and verifies**. How to use each tool lives in its own topic, linked from each section.

!!! tip "Rules"
    - `apt` first, `snap` for GUI apps, vendor repo/script when apt is outdated.
    - `pip install` only **inside a virtual env**. Ubuntu 23.04+ blocks system pip (`error: externally-managed-environment`).
    - `curl ... | sh` runs remote code. Open the URL first if unsure.
    - Run `sudo apt update` once before a group of installs. Not repeated below.

## Progress

- [ ] 1. Base system
- [ ] 2. Git and SSH
- [ ] 3. Browsers and editors
- [ ] 4. Languages: Python, Node.js
- [ ] 5. Databases: PostgreSQL, pgAdmin, Flyway
- [ ] 6. Verify everything

Before reinstalling or moving to a new machine: [Backup](backup.md).

---

## 1. Base system

### Update and clean

```bash
sudo apt update && sudo apt upgrade -y && sudo apt full-upgrade -y
sudo apt autoremove -y && sudo apt autoclean
```

### Essential packages

```bash
sudo apt install -y \
  build-essential make gcc g++ \
  software-properties-common apt-transport-https ca-certificates gnupg lsb-release \
  curl wget vim nano tree htop jq \
  zip unzip p7zip-full rsync \
  net-tools dnsutils iputils-ping netcat-openbsd lsof \
  openssh-client openssh-server
```

| Group | Packages | Used for |
|---|---|---|
| Build | `build-essential make gcc g++` | Compiling native packages (pip wheels, pyenv) |
| Repos | `software-properties-common ... lsb-release` | Adding vendor apt repos (Docker, GitHub CLI, Terraform) |
| Daily | `curl wget vim nano tree htop jq` | Downloads, editing, JSON, monitoring |
| Archives | `zip unzip p7zip-full rsync` | Compress, extract, sync |
| Network | `net-tools dnsutils iputils-ping netcat-openbsd lsof` | `ifconfig`, `dig`, `ping`, `nc`, ports |
| SSH | `openssh-client openssh-server` | Remote login, Git over SSH |

```bash
# verify
gcc --version && make --version
```

---

---

## 2. Git and SSH

```bash
sudo apt install -y git
git --version
```

Next:

- Name, email, editor: [Git cheat sheet → Setup](../../version-control/git/cheat-sheet.md#setup)
- SSH key for GitHub: [SSH](../linux/ssh.md)
- Work + personal GitHub accounts: [Multiple accounts](../../version-control/github/multiple-accounts.md)

---

## 3. Browsers and editors

### Browsers

=== "Chrome"

    ```bash
    cd /tmp
    
    wget https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb
    sudo apt install ./google-chrome-stable_current_amd64.deb -y
    
    rm google-chrome-stable_current_amd64.deb

    google-chrome --version
    ```

    Adds Google's apt repo, so `apt upgrade` updates Chrome.

=== "Firefox"

    ```bash
    # preinstalled (snap) on Ubuntu 22.04+
    firefox --version

    # if missing
    sudo snap install firefox
    ```

### VS Code

=== "command prompt"
    ```bash
    sudo snap install code --classic
    code --version

    # open current folder in vs code
    code . 
    ```

=== "Download from web"
    ```
    # Download the .deb package.
    # https://go.microsoft.com/fwlink/?LinkID=760868
    sudo apt install ./<file>.deb # Install the package
    ```

Extensions: [VS Code extensions](../../editors/vscode/extensions.md).

### Other editors

```bash
# PyCharm
sudo snap install pycharm-community --classic
pycharm-community

# Sublime Text (optional)
sudo snap install sublime-text --classic
subl

# vim, nano: installed in Essential packages
vim file.py
nano file.py
```

---

---

## 4. Languages

### Python

```bash
sudo apt install -y python3 python3-pip python3-venv python3-dev
python3 --version
which python3
```

uv (recommended) and Poetry (optional):

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
uv --version

curl -sSL https://install.python-poetry.org | python3 -
poetry --version
```

Using venv, uv, Poetry: [Python environments](../../languages/python/environments.md).

### Node.js

```bash
# Download and install nvm:
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.41.0/install.sh | bash

# in lieu of restarting the shell
\. "$HOME/.nvm/nvm.sh"

# Download and install Node.js:
nvm install 26

# Verify the Node.js version:
node -v # Should print "v26.14.0".

# Verify npm version:
npm -v # Should print "11.21.3".
```

---

## 5. Databases

### PostgreSQL

```bash
sudo apt install -y postgresql postgresql-contrib    # server + psql client
sudo systemctl enable --now postgresql              # start now and on boot
sudo systemctl status postgresql
psql --version
```

Set password, connect, users: [PostgreSQL cheat sheet](../../databases/postgresql/cheat-sheet.md).

### pgAdmin 4

```bash
# Add the official pgAdmin repository key
curl -fsS https://www.pgadmin.org/static/packages_pgadmin_org.pub | sudo gpg --dearmor --yes -o /etc/apt/keyrings/packages-pgadmin-org.gpg

# Create the repository configuration file
sudo tee /etc/apt/sources.list.d/pgadmin4.sources > /dev/null <<EOF
Types: deb
URIs: https://ftp.postgresql.org/pub/pgadmin/pgadmin4/apt/$(. /etc/os-release && echo ${UBUNTU_CODENAME:-$VERSION_CODENAME})
Suites: pgadmin4
Components: main
Signed-By: /etc/apt/keyrings/packages-pgadmin-org.gpg
EOF

# Install for both desktop and web modes
sudo apt update
sudo apt install -y pgadmin4

# Launch
pgadmin4
```

### Flyway

```bash
cd /tmp

wget https://download.red-gate.com/maven/release/com/redgate/flyway/flyway-commandline/13.13.0/flyway-commandline-13.13.0-linux-x64.tar.gz

# Extract the downloaded file:
tar -xzf flyway-commandline-13.13.0-linux-x64.tar.gz

# Move Flyway into /opt:
sudo mv flyway-13.13.0 /opt/flyway

# Create a symbolic link:
sudo ln -s /opt/flyway/flyway /usr/local/bin/flyway


# verify
flyway -v
```

---

## 6. Verify everything

```bash
gcc --version | head -1
git --version
google-chrome --version
code --version | head -1
python3 --version
uv --version
node -v && npm -v
psql --version
flyway -v
```
