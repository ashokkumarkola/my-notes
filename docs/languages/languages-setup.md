---
tags:
  - guide
  - languages
---

# Languages Setup

Python, Node.js, TypeScript, Java: language + runtime + package manager.

## Python

```bash
sudo apt install -y python3 python3-pip python3-venv python3-dev
```

### uv (recommended)

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Poetry (optional)

```bash
curl -sSL https://install.python-poetry.org | python3 -
```

### pyenv (optional)

Multiple Python versions. Skip if using `uv python install`.

```bash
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

Using venv, uv, Poetry: [Python environments](python/environments.md).

## Node.js

```bash
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.41.0/install.sh | bash
\. "$HOME/.nvm/nvm.sh"        # load nvm without restarting the shell
nvm install 26
```

## TypeScript

```bash
npm install -g typescript
```

## Java

```bash
sudo apt install -y openjdk-21-jdk
```

## Verify

```bash
python3 --version && uv --version
node -v && npm -v
tsc --version
java -version && javac -version
```
