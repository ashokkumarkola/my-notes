---
tags:
  - cheat-sheet
  - os
  - ubuntu
---

# Ubuntu Cheat Sheet

## Navigation + files

```bash
pwd; ls -lah; cd ~; cd -              # where, list, home, previous
mkdir -p a/b/c
touch f.txt
cp -r src dst
mv old new
rm -rf dir                            # no undo
cat f; less f; head -n 20 f; tail -f log
ln -s target link                     # symlink
tree -L 2 -I 'node_modules|.venv'
```

## Search

```bash
find . -name "*.md"
find . -type f -size +100M
grep -rn "text" .
grep -rni "text" --include=*.py .
```

## Permissions

```bash
chmod +x script.sh
chmod 644 f          # rw-r--r--
chmod 755 d          # rwxr-xr-x
chmod 400 key.pem    # owner read only
chown user:group f
sudo !!              # rerun last command with sudo
```

| Digit | Permission |
|---|---|
| 4 | read |
| 2 | write |
| 1 | execute |

Order: owner · group · others.

## Packages

```bash
sudo apt update                       # refresh index
sudo apt upgrade -y
sudo apt install -y git curl
sudo apt remove pkg
sudo apt autoremove
apt search pkg
apt list --installed | grep pkg
sudo dpkg -i file.deb
sudo snap install code --classic
```

## Processes + services

```bash
ps aux | grep name
top                                   # or htop
kill PID; kill -9 PID
pkill name
command &                             # run in background
jobs; fg %1
sudo systemctl status nginx
sudo systemctl start|stop|restart|enable nginx
journalctl -u nginx -f                # service logs
```

## Disk + system

```bash
df -h                 # disk free
du -sh *              # folder sizes
free -h               # memory
uname -a              # kernel
lsb_release -a        # Ubuntu version
nproc                 # CPU cores
```

## Network

```bash
ip a                              # IPs
ping -c 4 google.com
curl -I https://example.com
ss -tulpn                         # listening ports
sudo lsof -i :8000                # who uses port
ssh user@host
scp file user@host:/path
```

## Archives

```bash
tar -czvf out.tar.gz dir/          # create
tar -xzvf out.tar.gz               # extract
zip -r out.zip dir/; unzip out.zip
```

## Users + env

```bash
whoami; id
sudo adduser name
sudo usermod -aG docker $USER      # add to group, re-login
echo $PATH
export VAR=value                   # session only
nano ~/.bashrc; source ~/.bashrc   # persist
```

## Terminal shortcuts

| Key | Action |
|---|---|
| `Ctrl+Alt+T` | Open terminal |
| `Ctrl+C` | Stop command |
| `Ctrl+R` | Search history |
| `Ctrl+L` | Clear |
| `Ctrl+A / E` | Line start / end |
| `Ctrl+U` | Delete to line start |
| `Tab` | Autocomplete |
| `!!` | Repeat last command |

---

---

## Troubleshooting

### Network

```bash
ip addr                    # IP addresses
ip link                    # interfaces
ip route                   # routing table
curl -4 ifconfig.me        # public IP
resolvectl status          # DNS servers
dig google.com             # DNS lookup (or: nslookup)
ping -c 4 google.com       # connectivity
```

### Ports

```bash
sudo ss -tulnp             # all listening ports + process
sudo lsof -i :8000         # who uses port 8000
sudo fuser -k 8000/tcp     # kill process on port 8000
nc -zv localhost 5432      # is port open?
curl -I http://localhost:8000
```

### Processes

```bash
ps aux                     # all processes
pstree                     # tree
htop                       # interactive
pgrep NAME                 # find PID
ps -p PID -f               # details
kill PID                   # stop
kill -9 PID                # force stop
```

### Disk and memory

```bash
df -h                                # disk usage
df -i                                # inodes (full even with free space)
du -sh DIR                           # folder size
du -ah DIR | sort -rh | head -20     # biggest items
free -h                              # memory
```

### Services and logs

```bash
systemctl list-units --type=service --state=running
systemctl status SERVICE
sudo systemctl start SERVICE
sudo systemctl stop SERVICE
sudo systemctl restart SERVICE
sudo systemctl enable SERVICE        # start at boot
sudo systemctl disable SERVICE
sudo systemctl enable --now SERVICE           # enable + start

journalctl -u SERVICE -n 100        # last 100 lines
journalctl -u SERVICE -f            # follow
journalctl -xe                      # recent errors
journalctl -b                       # current boot
```

### Firewall (UFW)

!!! warning
    On a remote machine, `sudo ufw allow OpenSSH` **before** `sudo ufw enable`, or you lock yourself out.

```bash
sudo apt install ufw -y
sudo ufw allow OpenSSH
sudo ufw enable
sudo ufw status verbose
sudo ufw allow 8000/tcp
sudo ufw status numbered
sudo ufw delete allow 8000/tcp
sudo ufw disable
```

---

## Maintenance

### Routine update

Same as [Update and clean](../os-setup.md#update-and-clean), plus snaps:

```bash
sudo apt update && sudo apt upgrade -y
sudo apt autoremove -y && sudo apt clean
sudo snap refresh
```

### APT

```bash
apt search NAME
apt show NAME
sudo apt install NAME -y
sudo apt remove NAME
sudo apt purge NAME             # also remove config
apt list --installed
dpkg -l NAME
```

### Snap

```bash
snap find NAME
sudo snap install NAME
snap list
sudo snap refresh NAME
sudo snap remove NAME
```

### Power

```bash
sudo reboot
sudo poweroff
sudo shutdown +5          # in 5 minutes
sudo shutdown -c          # cancel
```

---