# Lab 06 — Часть 2: Terraform (state, plan, apply, drift)

Так как `terraform` не установлен в системе, здесь используется обёртка `./tf.sh`, запускающая официальный Docker-образ `hashicorp/terraform:1.9` в текущей директории.

## Быстрый старт

```bash
cd /home/sp1r14ual/devops-practice/lab-06-iac/part2-terraform
chmod +x tf.sh verify.sh
./tf.sh init
```

---

## Задания

### Задача 1. Починить `main.tf` и применить конфигурацию
1. Попробуй выполнить `./tf.sh validate` или `./tf.sh plan` — Terraform укажет на ошибку в `main.tf`.
2. Исправь ссылку `random_id.wrong.hex` на правильную (`random_id.server.hex`).

### Задача 2. Добавить `output` и сделать `apply`
1. Добавь в `main.tf` блок `output "server_id"`, который выводит `random_id.server.hex`.
2. Выполни:
   ```bash
   ./tf.sh plan
   ./tf.sh apply
   ```
3. Открой `terraform.tfstate` и посмотри, как именно Terraform сохранил состояние ресурсов и их ID.

### Задача 3. Почувствовать, как работает `state` и **drift detection**
1. Вручную измени файл `generated/app.conf` (например, поменяй `env=prod` на `env=broken`).
2. Запусти `./tf.sh plan` — посмотри, как Terraform сравнивает реальный файл со своим `terraform.tfstate` и предлагает вернуть всё как было!
3. Выполни `./tf.sh apply`, чтобы устранить дрейф, а затем проверь всё скриптом:
   ```bash
   ./verify.sh
   ```
