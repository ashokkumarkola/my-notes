---
tags:
  - guide
  - os
  - ubuntu
---

# Ubuntu Backup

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

## Restore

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
