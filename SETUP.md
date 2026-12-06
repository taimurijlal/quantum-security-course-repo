# Setting up the lab environment

> Last verified: 6 December 2026 · Docker Desktop 29.10 / Docker Compose 5.8 on macOS (Apple silicon). The same images build on Linux x86-64 in GitHub Actions.

You need this for Labs 2, 4 and 5 and bonus labs B2–B4 only. Labs 1, 3 and 6 and bonus labs B1 and B5 need just a web browser or a spreadsheet.

## 1. Install Docker

Docker runs small, isolated Linux "containers" on your computer. The lab environment is a set of containers, so everyone gets the same tools and versions.

| Your computer | What to install |
|---|---|
| Windows 10/11 | [Docker Desktop for Windows](https://docs.docker.com/desktop/setup/install/windows-install/) (choose the WSL 2 option) |
| Mac | [Docker Desktop for Mac](https://docs.docker.com/desktop/setup/install/mac-install/) (pick Apple silicon or Intel) |
| Linux | [Docker Engine](https://docs.docker.com/engine/install/) and the Compose plugin |

Docker Desktop is free for personal use, education and small businesses. Larger companies need a paid licence, so check with your IT team. Start Docker Desktop and wait until it says it's running.

Check that it works:

```bash
docker --version
docker compose version
```

## 2. Get the labs

With git:

```bash
git clone https://github.com/taimurijlal/quantum-security-course-repo.git
```

Or on the GitHub page click **Code → Download ZIP** and unzip it.

## 3. Start the environment

Open a terminal (Windows: PowerShell; Mac: Terminal) in the repository folder, then:

```bash
cd environment
docker compose up -d --build
```

The first build downloads and installs everything, so it takes about 5–10 minutes. Later starts take seconds.

Check that six containers are running (`certs` runs once and then exits, which is normal):

```bash
docker compose ps
```

## 4. Check the tool versions

```bash
docker compose exec toolbox verify.sh
```

You should see `verify.sh: ALL CHECKS PASSED`:

```
== Lab toolbox versions ==
OpenSSL:   OpenSSL 3.5.10 1 Dec 2026 (Library: OpenSSL 3.5.10 1 Dec 2026)
OpenSSH:   OpenSSH_10.6p2 Debian-1~bpo13+1, OpenSSL 3.5.10 1 Dec 2026
nmap:      Nmap version 7.95 ( https://nmap.org )
testssl:   3.2.1
csplit:    csplit (GNU coreutils) 9.7
python3:   Python 3.13.5
cryptography: 51.0.1
semgrep:   1.188.0

PASS  OpenSSL 3.5.10 >= 3.5
PASS  OpenSSH 10.6 >= 10.0
PASS  OpenSSL offers ML-KEM-768
PASS  OpenSSL offers ML-DSA-65
PASS  OpenSSH offers mlkem768x25519-sha256

verify.sh: ALL CHECKS PASSED
```

## 5. Open the toolbox

```bash
docker compose exec toolbox bash
```

Your prompt changes to `student@…:~/work$`. You're now inside the toolbox, and every lab command runs here.

- `~/work` is the `environment/work` folder on your computer. Save results there to open them in Excel or a text editor.
- `~/labs` and `~/bonus` are read-only copies of the `labs/` and `bonus/` folders.
- Type `exit` to leave the toolbox.

## 6. Stop or reset

| What | Command (run in `environment/`) |
|---|---|
| Stop, keeping everything | `docker compose stop` |
| Start again | `docker compose up -d` |
| Remove everything, including lab certificates (a fresh set is made next time) | `docker compose down -v` |

## Troubleshooting

| Problem | Fix |
|---|---|
| `Cannot connect to the Docker daemon` | Docker Desktop isn't running. Start it and wait. |
| `docker: command not found` | Close and reopen your terminal after installing Docker. On a Mac, Docker Desktop may need to finish its first-run setup. |
| Build fails at `apt-get update` | Network or proxy issue. The build downloads from `snapshot.debian.org` and `pypi.org`. Corporate proxies may block these; try another network, or ask IT. |
| `port is already allocated` | The lab doesn't publish ports to your computer, so this means another project is clashing. Run `docker compose down` in that project. |
| Linux: `Permission denied` when saving to `~/work` | The toolbox user has ID 1000; your Linux user has a different ID. In `environment/`, run `chmod 777 work` once. (Windows and Mac aren't affected.) |
| `verify.sh` fails | Rebuild without the cache: `docker compose build --no-cache` then `docker compose up -d`. |
| SSH labs say `Permission denied (publickey)` | Restart the toolbox: `docker compose restart toolbox`. |
| Windows: `bash\r: No such file or directory` | Git changed the line endings. Run `git config --global core.autocrlf input`, delete the folder and clone again. |
| Apple silicon or Intel? | Both work. The images are built for your computer's architecture automatically. |

## For maintainers: run all the tests

From the repository root:

```bash
scripts/test_labs.sh
```

It builds the environment, runs Labs 2, 4 and 5 and bonus labs B2–B4 inside the toolbox, and checks 33 key results (for example `X25519MLKEM768`, `mldsa65`, `NIST CURVE: P-256` and `mlkem768x25519-sha256`).
