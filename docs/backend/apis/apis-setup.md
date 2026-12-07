---
tags:
  - guide
  - backend
  - apis
---

# APIs Setup

API clients. `curl` comes with [OS Setup](../../os/os-setup.md).

## Postman, Bruno

```bash
sudo snap install postman
sudo snap install bruno       # offline, git-friendly collections
```

## HTTPie

```bash
sudo apt install -y httpie
```

## Verify

```bash
snap list postman bruno
http --version
```
