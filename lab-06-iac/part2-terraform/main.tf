terraform {
  required_version = ">= 1.5"
  required_providers {
    local = {
      source  = "hashicorp/local"
      version = "~> 2.5"
    }
    random = {
      source  = "hashicorp/random"
      version = "~> 3.6"
    }
  }
}

variable "env" {
  type    = string
  default = "prod"
}

resource "random_id" "server" {
  byte_length = 4
}

resource "local_file" "app_config" {
  filename = "${path.module}/generated/app.conf"
  # Задача 1: исправь ссылку на несуществующий ресурс random_id.wrong
  content  = "env=${var.env}\nserver_id=${random_id.wrong.hex}\n"
}

# Задача 2: добавь output "server_id", возвращающий random_id.server.hex
