---
tags:
  - notes
  - os
  - ssh
---

# SSH

Encrypted remote access. Used by Git, servers, cloud VMs.

## Key

```bash
ssh-keygen -t ed25519 -C "your@email.com"    # generate

eval "$(ssh-agent -s)"                       # start agent
ssh-add ~/.ssh/id_ed25519                    # load key

cat ~/.ssh/id_ed25519.pub                    # copy public key
# GitHub: Settings → SSH and GPG keys → New
```

## Test

```bash
ssh -T git@github.com
ssh -T git@gitlab.com
```

## Related

- [Multiple GitHub accounts](../../version-control/github/multiple-accounts.md)
- [Backup SSH keys](../ubuntu/backup.md)
