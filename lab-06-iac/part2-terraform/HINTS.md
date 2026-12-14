# Подсказки для Lab 06 Part 2 (Terraform)

<details>
<summary>Задача 1 и 2: готовые правки в main.tf</summary>

```hcl
resource "local_file" "app_config" {
  filename = "${path.module}/generated/app.conf"
  content  = "env=${var.env}\nserver_id=${random_id.server.hex}\n"
}

output "server_id" {
  value = random_id.server.hex
}
```

Команды:
```bash
./tf.sh init
./tf.sh plan
./tf.sh apply
```

</details>
