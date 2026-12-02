---
tags:
  - guide
  - os
  - ubuntu
---

# Ubuntu Developer Setup

Fresh Ubuntu → full dev machine. Work top to bottom. Skip what you don't need.

!!! tip "Rules used on this page"
    - Each tool: one block = install, verify, common use.
    - `apt` first, `snap` for GUI apps, vendor repo/script when apt is outdated.
    - `pip install` only **inside a virtual env**. Ubuntu 23.04+ blocks system pip (`error: externally-managed-environment`).
    - `curl ... | sh` runs remote code. Open the URL first if unsure.
    - Run `sudo apt update` once before a group of installs. Not repeated below.

## Progress

- [ ] 1. Base system
- [ ] 2. Git, GitHub, SSH
- [ ] 3. Browsers and editors
- [ ] 4. Python
- [ ] 5. Backend (FastAPI)
- [ ] 6. AI / LLM
- [ ] 7. Databases
- [ ] 8. API testing
- [ ] 9. Docker
- [ ] 10. Cloud CLIs
- [ ] 11. DevOps
- [ ] 12. Terminal productivity
- [ ] 13. Verify everything
- [ ] 14. Backup

Reference sections (use anytime): [Troubleshooting](#troubleshooting) · [Maintenance](#maintenance).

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
  curl wget git vim nano tree htop jq \
  zip unzip p7zip-full rsync \
  net-tools dnsutils iputils-ping netcat-openbsd lsof \
  openssh-client openssh-server \
  python3 python3-pip python3-venv python3-dev
```

| Group | Packages | Used for |
|---|---|---|
| Build | `build-essential make gcc g++` | Compiling native packages (pip wheels, pyenv) |
| Repos | `software-properties-common ... lsb-release` | Adding vendor apt repos (Docker, GitHub CLI, Terraform) |
| Daily | `curl wget git vim nano tree htop jq` | Downloads, editing, JSON, monitoring |
| Archives | `zip unzip p7zip-full rsync` | Compress, extract, sync |
| Network | `net-tools dnsutils iputils-ping netcat-openbsd lsof` | `ifconfig`, `dig`, `ping`, `nc`, ports |
| SSH | `openssh-client openssh-server` | Remote login, Git over SSH |
| Python | `python3 python3-pip python3-venv python3-dev` | Python + venv + headers |

```bash
# verify
gcc --version && make --version && git --version && python3 --version && pip3 --version
```

### System information

```bash
lsb_release -a          # Ubuntu version
uname -r                # kernel
hostnamectl             # hostname, OS, hardware
lscpu                   # CPU
free -h                 # memory
df -h                   # disk usage
lsblk                   # disks and partitions
```

---

## 2. Git, GitHub, SSH

Deeper notes: [Git cheat sheet](../../tools/git/cheat-sheet.md) · [Git commands](../../tools/git/git-commands.md) · [SSH keys](../../tools/git/add-ssh-keys.md).

### Git config

Git installed in [Essential packages](#essential-packages).

```bash
git config --global user.name "Your Name"
git config --global user.email "your@email.com"
git config --global init.defaultBranch main
git config --global core.editor "code --wait"

git config --list            # view
git config --global --edit   # edit file
```

### SSH key

```bash
# generate
ssh-keygen -t ed25519 -C "your@email.com"

# load into agent
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519

# copy public key → GitHub: Settings → SSH and GPG keys → New
cat ~/.ssh/id_ed25519.pub

# test
ssh -T git@github.com
ssh -T git@gitlab.com
```

`~/.ssh/config`:

```text
Host github.com
    HostName github.com
    User git
    IdentityFile ~/.ssh/id_ed25519
    IdentitiesOnly yes
```

```bash
# permissions (SSH refuses keys that are too open)
chmod 700 ~/.ssh
chmod 600 ~/.ssh/config ~/.ssh/id_ed25519
chmod 644 ~/.ssh/id_ed25519.pub
```

### SSH server (optional)

Only if other machines SSH **into** this one.

```bash
sudo systemctl enable --now ssh
systemctl status ssh
ssh -V
```

### GitHub CLI

Official apt repo (snap version not supported by GitHub).

```bash
sudo mkdir -p -m 755 /etc/apt/keyrings
wget -qO- https://cli.github.com/packages/githubcli-archive-keyring.gpg \
  | sudo tee /etc/apt/keyrings/githubcli-archive-keyring.gpg > /dev/null
sudo chmod go+r /etc/apt/keyrings/githubcli-archive-keyring.gpg
echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main" \
  | sudo tee /etc/apt/sources.list.d/github-cli.list > /dev/null
sudo apt update && sudo apt install gh -y

gh --version
gh auth login
```

```bash
gh auth status
gh repo list
gh repo clone OWNER/REPO
gh repo create
gh pr list
gh pr create
gh pr checkout PR_NUMBER
gh issue list
```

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

```bash
sudo snap install code --classic
code --version
```

```bash
code .                                   # open current folder
code -n .                                # new window
code file.py                             # open file
code --list-extensions                   # list
code --install-extension ms-python.python
sudo snap refresh code                   # update
```

Recommended extensions:

| Extension | Purpose |
|---|---|
| Python, Pylance, Python Debugger | Python language, IntelliSense, debugging |
| Ruff | Python lint + format |
| Jupyter | Notebooks |
| Docker | Containers |
| GitLens, GitHub Pull Requests | Git history, PRs |
| REST Client | API requests from `.http` files |
| YAML, Even Better TOML | Config files |
| Remote - SSH | Develop on remote machines |

More: [VS Code extensions](../../ide/vscode/extensions.md).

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

## 4. Python

More: [Python cheat sheet](../../languages/python/cheat-sheet.md).

### Check Python

Installed in [Essential packages](#essential-packages).

```bash
python3 --version
which python3
```

### Project environment

Pick one tool per project.

=== "venv + pip"

    Built in. No extra install.

    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install --upgrade pip

    pip install fastapi
    pip freeze > requirements.txt
    pip install -r requirements.txt
    pip list
    pip show fastapi

    deactivate
    rm -rf .venv          # remove env
    ```

=== "uv (recommended)"

    Fast. Manages venv, lock file and Python versions.

    ```bash
    curl -LsSf https://astral.sh/uv/install.sh | sh
    uv --version
    ```

    ```bash
    uv init my-project && cd my-project
    uv add fastapi                 # add dependency (creates .venv)
    uv add --dev pytest ruff       # dev dependency
    uv remove fastapi
    uv sync                        # install from lock file
    uv lock --upgrade && uv sync   # upgrade all
    uv run python main.py          # run inside env, no activate
    uv python install 3.12         # install another Python
    ```

=== "Poetry (optional)"

    ```bash
    curl -sSL https://install.python-poetry.org | python3 -
    poetry --version
    ```

    ```bash
    poetry new my-project          # or: poetry init (existing folder)
    poetry add fastapi
    poetry add --group dev pytest
    poetry install
    poetry run python main.py
    eval $(poetry env activate)    # Poetry 2.x; "poetry shell" removed
    ```

### pyenv (optional)

Multiple system-wide Python versions. Skip if using `uv python install`.

```bash
# build deps
sudo apt install -y make build-essential libssl-dev zlib1g-dev \
  libbz2-dev libreadline-dev libsqlite3-dev curl git libncursesw5-dev \
  xz-utils tk-dev libxml2-dev libxmlsec1-dev libffi-dev liblzma-dev

curl https://pyenv.run | bash
```

Add to `~/.bashrc`, then `source ~/.bashrc`:

```bash
export PYENV_ROOT="$HOME/.pyenv"
[[ -d $PYENV_ROOT/bin ]] && export PATH="$PYENV_ROOT/bin:$PATH"
eval "$(pyenv init - bash)"
```

```bash
pyenv install --list
pyenv install 3.12
pyenv versions
pyenv global 3.12     # default everywhere
pyenv local 3.12      # this folder (.python-version)
```

### Jupyter

Inside a venv.

```bash
pip install jupyterlab notebook ipykernel
jupyter --version
jupyter lab           # or: jupyter notebook
```

---

## 5. Backend (FastAPI)

More: [FastAPI cheat sheet](../../frameworks/fastapi/cheat-sheet.md).

### New project

```bash
mkdir fastapi-project && cd fastapi-project
python3 -m venv .venv && source .venv/bin/activate

# fastapi[standard] = fastapi + uvicorn[standard] + fastapi CLI + httpx + python-multipart + email-validator
pip install "fastapi[standard]"
```

`main.py`:

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello World"}
```

### Run

```bash
fastapi dev main.py                          # dev, auto-reload
fastapi run main.py                          # production mode

# or uvicorn directly
uvicorn main:app --reload
uvicorn main:app --reload --port 8080
uvicorn main:app --host 0.0.0.0 --port 8000  # reachable from LAN
```

| URL | Page |
|---|---|
| <http://127.0.0.1:8000> | App |
| <http://127.0.0.1:8000/docs> | Swagger UI |
| <http://127.0.0.1:8000/redoc> | ReDoc |

### Common dependencies

```bash
# app
pip install sqlalchemy alembic psycopg2-binary pydantic-settings python-dotenv requests

# dev
pip install pytest pytest-asyncio ruff mypy
```

### Alembic migrations

```bash
alembic init migrations
alembic revision --autogenerate -m "initial migration"
alembic upgrade head
alembic downgrade -1
alembic history
alembic current
```

---

## 6. AI / LLM

More: [LangChain cheat sheet](../../genai/langchain/cheat-sheet.md) · [GenAI cheat sheet](../../genai/cheat-sheet.md).

### LangChain + LangGraph

Inside a venv.

```bash
pip install -U langchain langgraph

# providers (install what you use)
pip install langchain-openai          # OpenAI
pip install langchain-anthropic       # Anthropic
pip install langchain-google-genai    # Gemini
pip install langchain-huggingface     # Hugging Face
pip install langchain-community       # community integrations

# embeddings
pip install sentence-transformers
```

### Data and ML libraries

```bash
pip install numpy pandas scipy scikit-learn matplotlib pillow tiktoken
```

Jupyter: see [Python → Jupyter](#jupyter).

### Ollama (local LLMs)

Install script also creates and starts the `ollama` service.

```bash
curl -fsSL https://ollama.com/install.sh | sh
ollama --version
systemctl status ollama
```

```bash
ollama pull llama3.2      # download
ollama run llama3.2       # chat
ollama list               # downloaded models
ollama ps                 # running models
ollama rm llama3.2        # delete
```

### Hugging Face CLI

```bash
pip install -U huggingface_hub
hf --help
hf auth login
```

---

## 7. Databases

More: [PostgreSQL cheat sheet](../../databases/psql/cheat-sheet.md) · [SQL cheat sheet](../../databases/sql/cheat-sheet.md).

Service commands (`start`, `stop`, `status`, logs): see [Troubleshooting → Services and logs](#services-and-logs).

### PostgreSQL

```bash
sudo apt install postgresql postgresql-contrib -y
sudo systemctl enable --now postgresql
psql --version
sudo -u postgres psql          # open psql as admin
```

Create app user + database (inside `psql`):

```sql
CREATE USER myuser WITH PASSWORD 'password';
CREATE DATABASE mydb OWNER myuser;   -- owner = full rights, works on PG15+
\l      -- list databases
\du     -- list users
\c mydb -- connect
\dt     -- list tables
\q      -- quit
```

```bash
psql -U myuser -h localhost -d mydb      # connect as app user
psql -U postgres -h localhost -l         # list databases
pg_dump -U postgres -h localhost mydb > backup.sql   # backup
psql -U postgres -h localhost mydb < backup.sql      # restore
```

### Redis

```bash
sudo apt install redis-server -y
sudo systemctl enable --now redis-server
redis-server --version
redis-cli ping                 # PONG
```

```bash
redis-cli                      # interactive
redis-cli SET key value
redis-cli GET key
redis-cli DEL key
redis-cli KEYS '*'             # dev only: blocks server on big DBs
```

### MongoDB (Docker)

Needs [Docker](#9-docker). Native install: [MongoDB docs](https://www.mongodb.com/docs/manual/installation/).

```bash
docker run -d --name mongodb -p 27017:27017 -v mongo-data:/data/db mongo
docker ps
docker exec -it mongodb mongosh
```

### GUI clients

```bash
# DBeaver: PostgreSQL, MySQL, MariaDB, SQLite, Oracle, SQL Server, MongoDB (plugin)
sudo snap install dbeaver-ce
dbeaver-ce
```

pgAdmin (optional): follow [pgAdmin apt install](https://www.pgadmin.org/download/pgadmin-4-apt/) for your Ubuntu release.

---

## 8. API testing

### GUI clients

```bash
sudo snap install postman      # launch: postman
sudo snap install bruno        # launch: bruno (offline, git-friendly collections)

snap list postman bruno        # verify
sudo snap refresh postman      # update
sudo snap remove postman       # uninstall
```

### Command line

=== "HTTPie"

    ```bash
    sudo apt install httpie -y
    http --version

    http GET    https://api.example.com/users
    http POST   https://api.example.com/users name=John
    http PUT    https://api.example.com/users/1 name=John
    http DELETE https://api.example.com/users/1
    http GET    https://api.example.com/users Authorization:"Bearer TOKEN"
    ```

=== "curl"

    ```bash
    curl https://api.example.com/users
    curl -X POST https://api.example.com/users \
      -H "Content-Type: application/json" \
      -d '{"name":"John"}'
    curl -X PUT    https://api.example.com/users/1
    curl -X DELETE https://api.example.com/users/1
    curl -I https://google.com                         # headers only
    curl -v https://google.com                         # verbose
    curl -o response.json https://api.example.com/users
    ```

---

## 9. Docker

### Install Docker Engine

```bash
# 1. remove conflicting packages
sudo apt remove docker.io docker-compose docker-compose-v2 docker-doc podman-docker containerd runc

# 2. Docker GPG key
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc

# 3. Docker repo
sudo tee /etc/apt/sources.list.d/docker.sources <<EOF
Types: deb
URIs: https://download.docker.com/linux/ubuntu
Suites: $(. /etc/os-release && echo "${UBUNTU_CODENAME:-$VERSION_CODENAME}")
Components: stable
Architectures: $(dpkg --print-architecture)
Signed-By: /etc/apt/keyrings/docker.asc
EOF

# 4. install
sudo apt update
sudo apt install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin -y
sudo systemctl enable --now docker

# 5. verify
docker --version
docker compose version
sudo docker run hello-world
```

### Run without sudo (optional)

```bash
sudo usermod -aG docker $USER
newgrp docker            # or log out and in
docker run hello-world
```

!!! warning
    `docker` group = root-level access. Add trusted users only.

### Common commands

```bash
# images
docker images
docker pull IMAGE
docker rmi IMAGE

# containers
docker ps                      # running
docker ps -a                   # all
docker run IMAGE
docker start CONTAINER
docker stop CONTAINER
docker restart CONTAINER
docker rm CONTAINER
docker logs -f CONTAINER
docker exec -it CONTAINER bash
docker inspect CONTAINER

# resources
docker network ls
docker volume ls
docker system df
```

### Compose

```bash
docker compose up -d             # start in background
docker compose up --build -d     # rebuild + start
docker compose down              # stop + remove
docker compose ps
docker compose logs -f
docker compose restart
docker compose build
```

### Cleanup

!!! danger "Deletes data"
    Check containers and volumes before pruning. `volume prune` deletes database data.

```bash
docker container prune       # stopped containers
docker image prune -a        # unused images
docker volume prune          # unused volumes
docker network prune         # unused networks
docker system prune -a       # all of the above except volumes
```

---

## 10. Cloud CLIs

More: [AWS cheat sheet](../../cloud/aws/cheat-sheet.md) · [Azure cheat sheet](../../cloud/azure/cheat-sheet.md).

### AWS CLI v2

```bash
cd /tmp
curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o awscliv2.zip
unzip -q awscliv2.zip
sudo ./aws/install              # update later: sudo ./aws/install --update
aws --version
```

```bash
aws configure sso               # SSO / Identity Center (recommended)
aws sso login --profile PROFILE
aws configure                   # access keys (personal accounts)

aws sts get-caller-identity     # who am I
aws configure list
aws configure list-profiles
aws configure get region
aws s3 ls --profile PROFILE
aws ec2 describe-instances
```

Config files: `~/.aws/config`, `~/.aws/credentials`.

### Azure CLI

```bash
curl -fsSL 'https://azurecliprod.blob.core.windows.net/$root/deb_install.sh' | sudo bash
az version
# update: sudo apt update && sudo apt install --only-upgrade azure-cli
```

```bash
az login                         # browser
az login --use-device-code       # no browser
az account show
az account list --output table
az account set --subscription SUBSCRIPTION_ID
az account get-access-token
az group list --output table
az vm list --output table
az storage account list --output table
az logout
```

### Credential safety

- No hardcoded keys. Use env vars locally.
- Prefer short-lived identity: AWS IAM roles / Identity Center, Azure Managed Identity / Entra ID.
- Never commit `.env`, `~/.aws/credentials`, or key files.
- Least-privilege permissions.

---

## 11. DevOps

### Terraform

```bash
wget -O- https://apt.releases.hashicorp.com/gpg \
  | gpg --dearmor | sudo tee /usr/share/keyrings/hashicorp-archive-keyring.gpg > /dev/null
echo "deb [signed-by=/usr/share/keyrings/hashicorp-archive-keyring.gpg] https://apt.releases.hashicorp.com $(. /etc/os-release && echo "${UBUNTU_CODENAME:-$VERSION_CODENAME}") main" \
  | sudo tee /etc/apt/sources.list.d/hashicorp.list
sudo apt update && sudo apt install terraform -y
terraform version
```

```bash
terraform init
terraform fmt
terraform validate
terraform plan
terraform apply
terraform destroy
terraform state list
terraform output
```

### Ansible

```bash
sudo apt install ansible -y
ansible --version
```

```bash
ansible all --list-hosts
ansible-inventory --list
ansible-playbook playbook.yml --check    # dry run
ansible-playbook playbook.yml
ansible-galaxy collection list
```

### kubectl

Change `v1.34` to the current Kubernetes minor version.

```bash
sudo mkdir -p -m 755 /etc/apt/keyrings
curl -fsSL https://pkgs.k8s.io/core:/stable:/v1.34/deb/Release.key \
  | sudo gpg --dearmor -o /etc/apt/keyrings/kubernetes-apt-keyring.gpg
sudo chmod 644 /etc/apt/keyrings/kubernetes-apt-keyring.gpg
echo 'deb [signed-by=/etc/apt/keyrings/kubernetes-apt-keyring.gpg] https://pkgs.k8s.io/core:/stable:/v1.34/deb/ /' \
  | sudo tee /etc/apt/sources.list.d/kubernetes.list
sudo apt update && sudo apt install kubectl -y
kubectl version --client
```

```bash
kubectl config get-contexts
kubectl config current-context
kubectl cluster-info
kubectl get nodes
kubectl get pods
kubectl get deployments
kubectl get services
kubectl get namespaces
kubectl describe pod POD
kubectl logs POD
kubectl apply -f deployment.yaml
kubectl delete -f deployment.yaml
```

### Helm

```bash
sudo snap install helm --classic
helm version
```

```bash
helm repo add NAME URL
helm repo update
helm repo list
helm search repo CHART
helm install RELEASE CHART
helm upgrade RELEASE CHART
helm list
helm uninstall RELEASE
```

### Minikube (optional)

Local Kubernetes cluster. Needs [Docker](#9-docker).

```bash
cd /tmp
curl -LO https://storage.googleapis.com/minikube/releases/latest/minikube-linux-amd64
sudo install minikube-linux-amd64 /usr/local/bin/minikube && rm minikube-linux-amd64
minikube version
```

```bash
minikube start --driver=docker
minikube status
minikube dashboard
minikube stop
minikube delete
```

---

## 12. Terminal productivity

More: [Terminal notes](terminal.md).

### Zsh + Oh My Zsh

```bash
sudo apt install zsh -y
zsh --version
chsh -s $(which zsh)          # default shell (log out and in)

sh -c "$(curl -fsSL https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh)"
```

Config: `~/.zshrc`. Apply changes: `source ~/.zshrc`.

### Powerlevel10k (optional)

Needs a Nerd Font in the terminal for icons.

```bash
git clone --depth=1 https://github.com/romkatv/powerlevel10k.git \
  ${ZSH_CUSTOM:-$HOME/.oh-my-zsh/custom}/themes/powerlevel10k
```

In `~/.zshrc`: `ZSH_THEME="powerlevel10k/powerlevel10k"`, then `source ~/.zshrc`. Wizard: `p10k configure`.

### CLI tools

```bash
sudo apt install -y fzf tmux bat eza zoxide
```

| Tool | Replaces | Use |
|---|---|---|
| `fzf` | manual search | Fuzzy finder; ++ctrl+r++ history search |
| `tmux` | many terminals | Sessions, splits, survives disconnect |
| `batcat` | `cat` | Syntax highlight, line numbers |
| `eza` | `ls` | `eza -la`, `eza --tree` |
| `zoxide` | `cd` | `z project` jumps to frequent dirs; `zi` interactive |

Shell setup (pick your shell):

=== "Bash"

    ```bash
    cat >> ~/.bashrc <<'EOF'
    alias bat='batcat'
    eval "$(zoxide init bash)"
    EOF
    source ~/.bashrc
    ```

=== "Zsh"

    ```bash
    cat >> ~/.zshrc <<'EOF'
    alias bat='batcat'
    eval "$(zoxide init zsh)"
    EOF
    source ~/.zshrc
    ```

### tmux basics

```bash
tmux new -s NAME            # new session
tmux ls                     # list
tmux attach -t NAME         # reattach
tmux kill-session -t NAME
tmux kill-server
```

| Keys | Action |
|---|---|
| ++ctrl+b++ ++c++ | New window |
| ++ctrl+b++ ++d++ | Detach |
| ++ctrl+b++ `%` | Split vertical |
| ++ctrl+b++ `"` | Split horizontal |
| ++ctrl+b++ ++arrow-up++ / ++arrow-down++ / ++arrow-left++ / ++arrow-right++ | Move between panes |

### GNOME Tweaks

```bash
sudo apt install gnome-tweaks gnome-shell-extensions -y
gnome-tweaks
```

---

## 13. Verify everything

Run after setup. Missing tool = `command not found`.

```bash
# base
lsb_release -a
git --version && curl --version | head -1 && jq --version && htop --version

# git / ssh
gh --version && ssh -V && ssh -T git@github.com

# python
python3 --version && uv --version && poetry --version

# editors / browsers
code --version && google-chrome --version && firefox --version

# backend / AI (inside project venv)
fastapi --version && ollama --version

# databases
psql --version && redis-cli ping
systemctl is-active postgresql redis-server

# api
http --version

# docker
docker --version && docker compose version && systemctl is-active docker

# cloud
aws --version && aws sts get-caller-identity
az version && az account show

# devops
terraform version && ansible --version && kubectl version --client && helm version
```

---

## 14. Backup

Run before reinstalling Ubuntu or moving to a new machine.

```bash
mkdir -p ~/backups

# configs
cp ~/.gitconfig ~/.bashrc ~/.profile ~/backups/ 2>/dev/null
cp ~/.zshrc ~/backups/ 2>/dev/null
tar -czf ~/backups/ssh-backup.tar.gz -C ~ .ssh

# VS Code
code --list-extensions > ~/backups/vscode-extensions.txt
cp -r ~/.config/Code/User ~/backups/vscode-user-settings

# installed software
apt list --installed > ~/backups/installed-packages.txt
snap list > ~/backups/installed-snaps.txt
```

!!! danger "Private keys"
    `ssh-backup.tar.gz` contains private keys. Encrypt it (`gpg -c ssh-backup.tar.gz`). Never upload it to a public repo or unencrypted cloud drive.

### Restore

```bash
# SSH keys
tar -xzf ~/backups/ssh-backup.tar.gz -C ~
chmod 700 ~/.ssh
chmod 600 ~/.ssh/id_ed25519
chmod 644 ~/.ssh/id_ed25519.pub

# configs
cp ~/backups/.gitconfig ~/backups/.bashrc ~/
cp -r ~/backups/vscode-user-settings/* ~/.config/Code/User/

# VS Code extensions
xargs -n 1 code --install-extension < ~/backups/vscode-extensions.txt
```

---

## Troubleshooting

### Network

```bash
ip addr                    # IP addresses
ip link                    # interfaces
ip route                   # routing table
curl -4 ifconfig.me        # public IP
resolvectl status          # DNS servers
dig google.com             # DNS lookup (or: nslookup)
ping -c 4 google.com       # connectivity
```

### Ports

```bash
sudo ss -tulnp             # all listening ports + process
sudo lsof -i :8000         # who uses port 8000
sudo fuser -k 8000/tcp     # kill process on port 8000
nc -zv localhost 5432      # is port open?
curl -I http://localhost:8000
```

### Processes

```bash
ps aux                     # all processes
pstree                     # tree
htop                       # interactive
pgrep NAME                 # find PID
ps -p PID -f               # details
kill PID                   # stop
kill -9 PID                # force stop
```

### Disk and memory

```bash
df -h                                # disk usage
df -i                                # inodes (full even with free space)
du -sh DIR                           # folder size
du -ah DIR | sort -rh | head -20     # biggest items
free -h                              # memory
```

### Services and logs

```bash
systemctl list-units --type=service --state=running
systemctl status SERVICE
sudo systemctl start SERVICE
sudo systemctl stop SERVICE
sudo systemctl restart SERVICE
sudo systemctl enable SERVICE        # start at boot
sudo systemctl disable SERVICE
sudo systemctl enable --now SERVICE           # enable + start

journalctl -u SERVICE -n 100        # last 100 lines
journalctl -u SERVICE -f            # follow
journalctl -xe                      # recent errors
journalctl -b                       # current boot
```

### Firewall (UFW)

!!! warning
    On a remote machine, `sudo ufw allow OpenSSH` **before** `sudo ufw enable`, or you lock yourself out.

```bash
sudo apt install ufw -y
sudo ufw allow OpenSSH
sudo ufw enable
sudo ufw status verbose
sudo ufw allow 8000/tcp
sudo ufw status numbered
sudo ufw delete allow 8000/tcp
sudo ufw disable
```

---

## Maintenance

### Routine update

Same as [Update and clean](#update-and-clean), plus snaps:

```bash
sudo apt update && sudo apt upgrade -y
sudo apt autoremove -y && sudo apt clean
sudo snap refresh
```

### APT

```bash
apt search NAME
apt show NAME
sudo apt install NAME -y
sudo apt remove NAME
sudo apt purge NAME             # also remove config
apt list --installed
dpkg -l NAME
```

### Snap

```bash
snap find NAME
sudo snap install NAME
snap list
sudo snap refresh NAME
sudo snap remove NAME
```

### Power

```bash
sudo reboot
sudo poweroff
sudo shutdown +5          # in 5 minutes
sudo shutdown -c          # cancel
```

---

## References

| Tool | Docs |
|---|---|
| Ubuntu | <https://help.ubuntu.com> |
| Python | <https://docs.python.org/3/> |
| uv | <https://docs.astral.sh/uv/> |
| FastAPI | <https://fastapi.tiangolo.com> |
| LangChain / LangGraph | <https://docs.langchain.com> |
| PostgreSQL | <https://www.postgresql.org/docs/> |
| Redis | <https://redis.io/docs/> |
| Docker | <https://docs.docker.com/engine/install/ubuntu/> |
| AWS CLI | <https://docs.aws.amazon.com/cli/> |
| Azure CLI | <https://learn.microsoft.com/cli/azure/> |
| Terraform | <https://developer.hashicorp.com/terraform/docs> |
| Kubernetes | <https://kubernetes.io/docs/> |
| Git | <https://git-scm.com/doc> |
| GitHub CLI | <https://cli.github.com/manual/> |

## Related

- [Ubuntu cheat sheet](cheat-sheet.md)
- [Terminal](terminal.md)
- [OS cheat sheet](../cheat-sheet.md)
- [Git cheat sheet](../../tools/git/cheat-sheet.md)
- [VS Code](../../ide/vscode/index.md)
