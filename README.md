# DevOps Practice Labs — Учебная среда «Теория → Практика»

Локальный тренажёр по DevOps от базового Linux и сетей (включая **NAT и приватные адреса**) до Kubernetes и мониторинга.

## Интерактивная веб-платформа (как на Prostodevops)

Запусти локальный учебный портал, где каждый урок построен по схеме **Теория → Интерактивный тренажёр/Квиз → Практика со встроенным терминалом и автопроверкой**:

```bash
chmod +x start-platform.sh
./start-platform.sh
```

Открой в браузере: `http://127.0.0.1:8888` (по умолчанию откроется урок **«NAT и приватные адреса»**, а в боковом меню доступны все 8 модулей и 33 урока/лабы).

---

## Программа по разделам (Теория + Лабы)

| Раздел и теория | Лабораторная работа | Стек / инструменты | Что отрабатываем |
| :--- | :--- | :--- | :--- |
| **01. Linux**<br>[Теория](docs/theory/01-linux.md) | [lab-01-linux](lab-01-linux/README.md) | Linux, Docker | Занятые порты (`ss`), `lsof +L1`, права (`chmod`/`chown`), анализ логов (`awk`/`sort`/`uniq`) |
| | [lab-01b-linux-system](lab-01b-linux-system/README.md) | Linux, Docker | Runaway CPU-процесс, битые симлинки, `CRLF`, `find -mtime`, `tar`/`jq`, `/etc/cron.d/` |
| | [lab-01c-linux-network](lab-01c-linux-network/README.md) | Linux, Compose | `/etc/hosts` hijack, `127.0.0.1` vs `0.0.0.0`, `curl -fsSL`, `refused` vs `timeout` (`nc`) |
| | [lab-01d-linux-bash-scripting](lab-01d-linux-bash-scripting/README.md) | Bash, Docker | Кавычки, аргументы `$1`, потоки `stdout`/`stderr`, `while read`, функции, `trap`, `export` |
| | [lab-01e-linux-files-packages-links](lab-01e-linux-files-packages-links/README.md) | Linux, `dpkg`, `tar` | Жёсткие vs мягкие ссылки, `inode`, установка `.deb` (`dpkg`), `tar -cjf`, `/etc/fstab` |
| | [lab-01f-linux-users-acl-caps](lab-01f-linux-users-acl-caps/README.md) | Linux, `sudo`, `ACL` | `sudoers.d` (`visudo`), `SGID` + `Sticky bit`, `umask`, `setfacl`/`getfacl`, `setcap` |
| | [lab-01g-linux-processes-systemd-limits](lab-01g-linux-processes-systemd-limits/README.md) | Linux, `systemd` | Сигналы `SIGHUP`/`SIGKILL`, зомби (`Z`), unit-файл `.service`, `limits.d`, `UTC`, `free -m` |
| | [lab-01h-linux-ssh-nftables](lab-01h-linux-ssh-nftables/README.md) | SSH, `nftables`, Compose | Ключи и `~/.ssh/config`, `scp`, hardening `sshd_config`, файрвол `nftables` (`nft -c -f`) |
| | [lab-01i-linux-text-storage](lab-01i-linux-text-storage/README.md) | Linux, `sed`/`awk`, `inode` | `find + tee + xargs`, рефакторинг `sed -i`, подсчёты `awk`, нехватка `inode` (`df -i`), FHS (`type`) |
| | [lab-01j-linux-resources-cgroups](lab-01j-linux-resources-cgroups/README.md) | Linux, `cgroups`, OOM | Контекст `/proc/<PID>`, CPU `renice`, `free -m` (`available`), `/sys/fs/cgroup/memory.max`, `oom_score_adj` |
| **02. Сети и Nginx**<br>[Теория](docs/theory/02-networking-nat-nginx.md) | [lab-02d-nat-private-ips](lab-02d-nat-private-ips/README.md) | Linux NAT, `iptables`, Compose | Приватные адреса (RFC 1918, CGNAT), `SNAT`/`MASQUERADE`, `DNAT` (Port Forwarding), счётчики `nat` |
| | [lab-02-nginx](lab-02-nginx/README.md) | Nginx, DNS, Compose | `502 Bad Gateway`, DNS-имена, `proxy_pass` со слэшем, заголовки, `server_name` |
| | [lab-02b-nginx-tls-limits](lab-02b-nginx-tls-limits/README.md) | Nginx, TLS, Compose | `413` (`client_max_body_size`), `504` (`proxy_read_timeout`), HTTPS + `301`, `alias` + `Cache-Control` |
| | [lab-02c-nginx-lb-security](lab-02c-nginx-lb-security/README.md) | Nginx, Compose | `upstream` балансировка, `limit_req` (`429`), ACL (`allow`/`deny` -> `403`), `gzip` |
| **03. Git**<br>[Теория](docs/theory/03-git.md) | [lab-03-git](lab-03-git/README.md) | Git | Merge-конфликты, `git commit --amend`, `git revert`, спасение через `git reflog` |
| | [lab-03b-git-rebase-stash](lab-03b-git-rebase-stash/README.md) | Git | `git rebase` с конфликтом, `git cherry-pick`, `git stash`, сквош через `git reset --soft` |
| | [lab-03c-git-bisect-tags](lab-03c-git-bisect-tags/README.md) | Git | `git bisect`, удаление секрета (`git rm --cached` + `.gitignore`), теги, `detached HEAD` |
| **04. Docker**<br>[Теория](docs/theory/04-docker.md) | [lab-04-docker](lab-04-docker/README.md) | Docker, Compose | Кэш слоёв и `.dockerignore`, `Exited (1)` / `Exited (137)` OOM, `named volume`, сети |
| | [lab-04b-docker-multistage](lab-04b-docker-multistage/README.md) | Docker, Compose | Multi-stage build, non-root `USER`, `HEALTHCHECK` + `service_healthy`, `:ro` bind mount |
| | [lab-04c-docker-compose-debug](lab-04c-docker-compose-debug/README.md) | Docker, Compose | `env_file`, ловушка bind mount (директория вместо файла), `ENTRYPOINT` vs `CMD`, `profiles` |
| **05. CI/CD**<br>[Теория](docs/theory/05-cicd.md) | [lab-05-cicd](lab-05-cicd/README.md) | Bash, Python, Docker, GHA | Юнит-тесты, `set -euo pipefail`, smoke-test, `.github/workflows/ci.yml` |
| | [lab-05b-cicd-stages](lab-05b-cicd-stages/README.md) | Bash, Python, Docker, GHA | Поиск секретов, `.env.ci`, версионирование образов, `matrix` и `upload-artifact` |
| | [lab-05c-cicd-bluegreen](lab-05c-cicd-bluegreen/README.md) | Bash, Nginx, Docker, GHA | Локальный zero-downtime Blue-Green деплой, `rollback.sh`, `concurrency` и `permissions` |
| **06. IaC**<br>[Теория](docs/theory/06-iac.md) | [lab-06-iac](lab-06-iac/part1-ansible/README.md) | Ansible + Terraform | [Часть 1: Ansible](lab-06-iac/part1-ansible/README.md) (inventory, playbook) и [Часть 2: Terraform](lab-06-iac/part2-terraform/README.md) (`state`/drift) |
| | [lab-06b-ansible-templates](lab-06b-ansible-templates/README.md) | Ansible, Docker | `group_vars`, шаблоны Jinja2 (`.j2`), `handlers` (`notify`), `tags`, идемпотентность |
| | [lab-06c-terraform-modules](lab-06c-terraform-modules/README.md) | Terraform (Docker) | `validation`, `locals`, `for_each`, локальные модули, `outputs` |
| **07. Kubernetes**<br>[Теория](docs/theory/07-kubernetes.md) | [lab-07-kubernetes](lab-07-kubernetes/README.md) | `k3d`, `kubectl` | `ImagePullBackOff`, `CrashLoopBackOff`, `ConfigMap`, `Service` endpoints, `Ingress` |
| | [lab-07b-k8s-probes-resources](lab-07b-k8s-probes-resources/README.md) | `k3d`, `kubectl` | `readinessProbe` (`0/1`), `OOMKilled`, `Pending` (`requests.cpu`), `Secret` |
| | [lab-07c-k8s-storage-jobs](lab-07c-k8s-storage-jobs/README.md) | `k3d`, `kubectl` | `InitContainer`, `ConfigMap` volume mount, `Job`, `PersistentVolumeClaim` (`local-path`) |
| **08. Мониторинг**<br>[Теория](docs/theory/08-monitoring.md) | [lab-08-monitoring](lab-08-monitoring/README.md) | Prometheus, Grafana | Scrape targets, PromQL, разбор инцидента с `500`, правила алертов |
| | [lab-08b-monitoring-latency](lab-08b-monitoring-latency/README.md) | Prometheus, Grafana | `metrics_path`, гистограммы (`histogram_quantile` p95), отладка latency, JSON-дашборд |
| | [lab-08c-monitoring-incident](lab-08c-monitoring-incident/README.md) | Prometheus, Grafana, Redis | Расследование каскадного `502` (`gateway -> orders -> redis`), `InstanceDown`, `POSTMORTEM.md` |

> **Совет:** перед запуском следующей контейнерной или `k3d`-лабы останавливай предыдущую (`docker compose down` / `./cleanup.sh` или кнопкой «Остановить» в веб-платформе), чтобы не занимать лишнюю память и порты.
