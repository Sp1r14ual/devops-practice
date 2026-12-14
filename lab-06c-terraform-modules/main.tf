terraform {
  required_version = ">= 1.5"
  required_providers {
    local = {
      source  = "hashicorp/local"
      version = "~> 2.5"
    }
  }
}

# Задача 1: добавь locals { name_prefix = "svc-${var.environment}" }

# Задача 3: замени дублирование на вызов модуля ./modules/service_config с for_each = var.services
resource "local_file" "auth_only" {
  filename = "${path.module}/generated/todo.conf"
  content  = "TODO\n"
}
