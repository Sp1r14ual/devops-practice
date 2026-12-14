# Lab 06c: Terraform — `variables` validation, `locals`, `for_each` и модули

Третья лаба по IaC: осваиваем переиспользуемые локальные модули Terraform, цикл `for_each`, `locals` и валидацию входных переменных.

## Быстрый старт

```bash
cd /home/sp1r14ual/devops-practice/lab-06c-terraform-modules
chmod +x tf.sh verify.sh
./tf.sh init
```

Проверка прогресса:
```bash
./verify.sh
```

---

## Задания

### Задача 1. Валидация переменной и `locals`
1. В `variables.tf` добавь блок `validation` для переменной `environment`, разрешающий только значения `"dev"`, `"staging"`, `"prod"`:
   ```hcl
   validation {
     condition     = contains(["dev", "staging", "prod"], var.environment)
     error_message = "Environment must be dev, staging, or prod."
   }
   ```
2. В `main.tf` добавь блок `locals`:
   ```hcl
   locals {
     name_prefix = "svc-${var.environment}"
   }
   ```

---

### Задача 2. Дописать локальный модуль `./modules/service_config`
1. В `modules/service_config/main.tf` опиши ресурс `local_file` с именем `config`:
   - `filename = "${var.output_dir}/${var.prefix}-${var.service_name}.conf"`
   - `content  = "service=${var.service_name}\nport=${var.port}\n"`
2. В `modules/service_config/outputs.tf` добавь `output "config_path"`, возвращающий `local_file.config.filename`.

---

### Задача 3. Подключить модуль через `for_each`
В корневом `main.tf` удали временный `local_file.auth_only` и подключи модуль `services`:
```hcl
module "services" {
  source   = "./modules/service_config"
  for_each = var.services

  prefix       = local.name_prefix
  service_name = each.key
  port         = each.value.port
  output_dir   = "${path.module}/generated"
}
```
Выполни `./tf.sh init` (обязательно после добавления нового `module`!) и `./tf.sh apply`.

---

### Задача 4. Настроить `outputs.tf`
В `outputs.tf` добавь `output "generated_files"`, который возвращает map `{ auth = "...", billing = "...", orders = "..." }` из `module.services`, и примени `./tf.sh apply`.  
Проверь `terraform state list` через `./tf.sh state list`.
