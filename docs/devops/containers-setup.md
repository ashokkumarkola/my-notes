---
tags:
  - guide
  - devops
---

# Containers Setup

Docker, Kubernetes tools.

## Docker Engine

```bash
# remove conflicting packages
sudo apt remove docker.io docker-compose docker-compose-v2 docker-doc podman-docker containerd runc

# repo key
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc

# repo
sudo tee /etc/apt/sources.list.d/docker.sources <<EOF
Types: deb
URIs: https://download.docker.com/linux/ubuntu
Suites: $(. /etc/os-release && echo "${UBUNTU_CODENAME:-$VERSION_CODENAME}")
Components: stable
Architectures: $(dpkg --print-architecture)
Signed-By: /etc/apt/keyrings/docker.asc
EOF

# install
sudo apt update
sudo apt install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
sudo systemctl enable --now docker
```

Run without `sudo` (optional):

```bash
sudo usermod -aG docker $USER
newgrp docker                 # or log out and in
```

!!! warning
    `docker` group = root-level access. Trusted users only.

## kubectl

Change `v1.34` to the current Kubernetes minor version.

```bash
sudo mkdir -p -m 755 /etc/apt/keyrings
curl -fsSL https://pkgs.k8s.io/core:/stable:/v1.34/deb/Release.key \
  | sudo gpg --dearmor -o /etc/apt/keyrings/kubernetes-apt-keyring.gpg
sudo chmod 644 /etc/apt/keyrings/kubernetes-apt-keyring.gpg
echo 'deb [signed-by=/etc/apt/keyrings/kubernetes-apt-keyring.gpg] https://pkgs.k8s.io/core:/stable:/v1.34/deb/ /' \
  | sudo tee /etc/apt/sources.list.d/kubernetes.list
sudo apt update && sudo apt install -y kubectl
```

## Helm

```bash
sudo snap install helm --classic
```

## Minikube (optional)

Local Kubernetes cluster on Docker.

```bash
cd /tmp
curl -LO https://storage.googleapis.com/minikube/releases/latest/minikube-linux-amd64
sudo install minikube-linux-amd64 /usr/local/bin/minikube && rm minikube-linux-amd64
minikube start --driver=docker
```

## Verify

```bash
docker --version && docker compose version
docker run hello-world
kubectl version --client
helm version
minikube status
```
