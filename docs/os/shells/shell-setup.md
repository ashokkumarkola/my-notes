---
tags:
  - guide
  - os
---

# Shell Setup

Zsh, Oh My Zsh, terminal tools.

## Zsh + Oh My Zsh

```bash
sudo apt install -y zsh
chsh -s $(which zsh)          # default shell (log out and in)
sh -c "$(curl -fsSL https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh)"
```

Config: `~/.zshrc`. Apply: `source ~/.zshrc`.

## Powerlevel10k (optional)

Needs a Nerd Font in the terminal.

```bash
git clone --depth=1 https://github.com/romkatv/powerlevel10k.git \
  ${ZSH_CUSTOM:-$HOME/.oh-my-zsh/custom}/themes/powerlevel10k
```

`~/.zshrc`: `ZSH_THEME="powerlevel10k/powerlevel10k"`. Wizard: `p10k configure`.

## CLI tools

```bash
sudo apt install -y fzf tmux bat eza zoxide
```

| Tool | Replaces | Use |
|---|---|---|
| `fzf` | manual search | Fuzzy finder; ++ctrl+r++ history search |
| `tmux` | many terminals | Sessions, splits, survives disconnect |
| `batcat` | `cat` | Syntax highlight, line numbers |
| `eza` | `ls` | `eza -la`, `eza --tree` |
| `zoxide` | `cd` | `z project` jumps to frequent dirs |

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

## Verify

```bash
echo $SHELL
zsh --version && fzf --version && tmux -V && eza --version | head -1 && zoxide --version
```
