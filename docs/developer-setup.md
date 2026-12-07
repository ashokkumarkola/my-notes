---
tags:
  - guide
---

# Developer Setup

Fresh Ubuntu → full dev machine. Go in order, skip what you don't need. Each step is its own page.

!!! tip "Rules"
    - `apt` first, `snap` for GUI apps, vendor repo/script when apt is outdated.
    - `pip install` only **inside a virtual env**. Ubuntu 23.04+ blocks system pip (`error: externally-managed-environment`).
    - `curl ... | sh` runs remote code. Open the URL first if unsure.
    - Run `sudo apt update` once before a group of installs. Not repeated in the pages.

## Steps

- [ ] 1. [OS](os/os-setup.md): updates, build tools, curl, browsers
- [ ] 2. [Version control](version-control/version-control-setup.md): Git, SSH key, GitHub CLI
- [ ] 3. [Editors](editors/editors-setup.md): VS Code, PyCharm
- [ ] 4. [Shell](os/shells/shell-setup.md): Zsh, Oh My Zsh, fzf, tmux
- [ ] 5. [Languages](languages/languages-setup.md): Python, uv, Node.js, TypeScript, Java
- [ ] 6. [Containers](devops/containers-setup.md): Docker, kubectl, Helm, Minikube
- [ ] 7. [Databases](databases/databases-setup.md): PostgreSQL, pgAdmin, Redis, MongoDB, Flyway
- [ ] 8. [Backend](backend/backend-setup.md): FastAPI, Express.js
- [ ] 9. [APIs](backend/apis/apis-setup.md): Postman, Bruno, HTTPie
- [ ] 10. [Frontend](frontend/frontend-setup.md): React (Vite)
- [ ] 11. [AI](ai/ai-setup.md): LangChain, Jupyter, Ollama, Hugging Face
- [ ] 12. [DevOps](devops/devops-setup.md): Terraform, Ansible
- [ ] 13. [Cloud](cloud/cloud-setup.md): AWS CLI, Azure CLI
- [ ] 14. [Documentation](documentation/documentation-setup.md): MkDocs

Before reinstalling or moving to a new machine: [Backup](os/ubuntu/backup.md).
