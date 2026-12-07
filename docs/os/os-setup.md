---
tags:
  - guide
  - os
  - ubuntu
---

# OS Setup

Ubuntu base system.

## Update and clean

```bash
sudo apt update && sudo apt upgrade -y && sudo apt full-upgrade -y
sudo apt autoremove -y && sudo apt autoclean
```

## Essential packages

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

## Browsers

=== "Chrome"

    ```bash
    cd /tmp
    wget https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb
    sudo apt install -y ./google-chrome-stable_current_amd64.deb
    rm google-chrome-stable_current_amd64.deb
    ```

    Adds Google's apt repo, so `apt upgrade` updates Chrome.

=== "Firefox"

    ```bash
    firefox --version             # preinstalled (snap) on 22.04+
    sudo snap install firefox     # if missing
    ```

## SSH server (optional)

Only if other machines SSH into this one.

```bash
sudo systemctl enable --now ssh
```

## GNOME Tweaks (optional)

```bash
sudo apt install -y gnome-tweaks gnome-shell-extensions
```

## Verify

```bash
lsb_release -a
gcc --version && make --version
curl --version | head -1 && jq --version
google-chrome --version && firefox --version
systemctl is-active ssh
```
