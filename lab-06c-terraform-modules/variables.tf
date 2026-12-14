variable "environment" {
  type    = string
  default = "prod"

  # Задача 1: добавь блок validation, разрешающий только "dev", "staging", "prod"
}

variable "services" {
  type = map(object({
    port = number
  }))
  default = {
    auth    = { port = 8001 }
    billing = { port = 8002 }
    orders  = { port = 8003 }
  }
}
