# Подсказки для Lab 06c

<details>
<summary>Задача 1: validation и locals</summary>

`variables.tf`:
```hcl
variable "environment" {
  type    = string
  default = "prod"

  validation {
    condition     = contains(["dev", "staging", "prod"], var.environment)
    error_message = "Environment must be dev, staging, or prod."
  }
}
```

</details>

<details>
<summary>Задача 2: modules/service_config/main.tf и outputs.tf</summary>

`modules/service_config/main.tf`:
```hcl
resource "local_file" "config" {
  filename = "${var.output_dir}/${var.prefix}-${var.service_name}.conf"
  content  = "service=${var.service_name}\nport=${var.port}\n"
}
```

`modules/service_config/outputs.tf`:
```hcl
output "config_path" {
  value = local_file.config.filename
}
```

</details>

<details>
<summary>Задачи 3 и 4: корневые main.tf и outputs.tf</summary>

`main.tf`:
```hcl
terraform {
  required_version = ">= 1.5"
  required_providers {
    local = {
      source  = "hashicorp/local"
      version = "~> 2.5"
    }
  }
}

locals {
  name_prefix = "svc-${var.environment}"
}

module "services" {
  source   = "./modules/service_config"
  for_each = var.services

  prefix       = local.name_prefix
  service_name = each.key
  port         = each.value.port
  output_dir   = "${path.module}/generated"
}
```

`outputs.tf`:
```hcl
output "generated_files" {
  value = { for k, m in module.services : k => m.config_path }
}
```

Не забудь после добавления модуля выполнить `./tf.sh init`, а затем `./tf.sh apply`!

</details>
