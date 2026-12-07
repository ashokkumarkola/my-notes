---
tags:
  - guide
  - editors
  - vscode
---

# Editors Setup

VS Code, PyCharm, Sublime Text.

## VS Code

=== "snap"

    ```bash
    sudo snap install code --classic
    ```

=== ".deb"

    ```bash
    # download: https://go.microsoft.com/fwlink/?LinkID=760868
    sudo apt install ./<file>.deb
    ```

Extensions: [VS Code extensions](vscode/extensions.md).

## PyCharm

```bash
sudo snap install pycharm-community --classic
```

## Sublime Text (optional)

```bash
sudo snap install sublime-text --classic
```

## Verify

```bash
code --version
snap list pycharm-community sublime-text
```
