---
tags:
  - guide
  - cloud
  - aws
  - azure
---

# Cloud Setup

AWS CLI, Azure CLI.

## AWS CLI v2

```bash
cd /tmp
curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o awscliv2.zip
unzip -q awscliv2.zip
sudo ./aws/install            # update later: sudo ./aws/install --update

aws configure sso             # SSO / Identity Center (recommended)
aws configure                 # or access keys (personal accounts)
```

Config files: `~/.aws/config`, `~/.aws/credentials`.

## Azure CLI

```bash
curl -fsSL 'https://azurecliprod.blob.core.windows.net/$root/deb_install.sh' | sudo bash
az login                      # or: az login --use-device-code
```

!!! warning "Credentials"
    No hardcoded keys. Never commit `.env`, `~/.aws/credentials` or key files. Prefer SSO / short-lived identity.

## Verify

```bash
aws --version && aws sts get-caller-identity
az version && az account show
```
