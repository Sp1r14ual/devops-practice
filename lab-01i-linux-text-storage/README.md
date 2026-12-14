# Lab 01i: Поиск и правка текста (`find`, `xargs`, `tee`, `sed`, `awk`), `inode` и FHS

Практика по конвейерной обработке файлов, массовой правке конфигов на лету (`sed -i`), подсчётам в `awk`, освобождению `inode` и пониманию стандартной иерархии каталогов Linux (FHS).

## Быстрый старт

```bash
cd /home/sp1r14ual/devops-practice/lab-01i-linux-text-storage
docker compose up -d --build
docker compose exec server bash
```

Проверка: `/opt/verify.sh`

---

## Задания

### Задача 1. Конвейер `find` + `tee` + `xargs`
В `/opt/artifacts/` лежат три тяжёлых лога (> 500 КБ) и два маленьких `keep_*.log`.  
Одной связкой команд найди все файлы `*.log` размером больше `500k`, сохрани их пути через `tee` в `/root/answers/removed_logs.txt` и одновременно удали их через `xargs rm -f` (не задев `keep_*.log`!).

---

### Задача 2. Рефакторинг конфига через `sed` и расчёт в `awk`
1. В `/etc/app/endpoints.conf` нужно перевести адреса на HTTPS и убрать строку с комментарием `#`:
   - замени `http://` на `https://` через `sed -i`
   - удали строки, начинающиеся с `#` (`sed -i '/^#/d'`).
2. В `/var/log/orders.csv` хранится таблица `id,service,latency_ms`. Посчитай сумму всех `latency_ms` (кроме строки заголовка) через `awk -F,` и запиши в `/root/answers/orders_stats.txt`:
   ```text
   SUM_MS=<число>
   ```

---

### Задача 3. Очистка мелких файлов и `inode` (`df -i`)
Посмотри `df -i /var/spool/sessions` — в `/var/spool/sessions/` накопилось 2000 пустых файлов `sess_*`, которые расходуют индексные дескрипторы (`inode`) при почти нулевом объёме на диске.  
Удали все `sess_*` (через `find ... -delete` или `xargs`) и снова проверь `df -i`.

---

### Задача 4. Оболочка (`type`) и структура каталогов (FHS)
Проверь командой `type cd`, что представляет собой `cd` (встроенная команда оболочки `builtin` или внешний бинарник).  
Запиши ответы в `/root/answers/fhs.txt`:
```text
CD_TYPE=builtin
CONFIGS_DIR=/etc
LOGS_DIR=/var/log
```
