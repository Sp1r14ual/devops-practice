MODULE = {
    "id": "linux",
    "order": 1,
    "title": "Модуль 1. Linux и Bash",
    "description": "Командная строка, Bash-скриптинг, FHS, диски/inode, права/ACL/Capabilities, процессы/systemd, SSH/nftables и диагностика ресурсов.",
    "theory_overview": """
<h2>Полная архитектура и диагностика Linux для DevOps / SRE</h2>
<p>Практически весь продакшен (контейнеры, ноды Kubernetes, облачные ВМ, CI-раннеры) работает на Linux. Чтобы уверенно расследовать инциденты и автоматизировать инфраструктуру, важно понимать систему на 7 уровнях:</p>
<ol>
  <li><strong>Командная строка и FHS:</strong> DevOps/SRE (SLI/SLO, Error Budget), shell vs terminal, <code>type</code>/<code>man</code>, структура каталогов (<code>/etc</code>, <code>/var</code>, <code>/opt</code>, <code>/proc</code>, <code>/sys</code>).</li>
  <li><strong>Текстовый процессинг и пакеты:</strong> <code>grep</code>, <code>find</code>, <code>sed</code>, <code>awk</code>, <code>xargs</code>, <code>tee</code>, <code>apt</code>/<code>dpkg</code>.</li>
  <li><strong>Bash-автоматизация:</strong> кавычки (<code>"..."</code> vs <code>'...'</code>), потоки (<code>0/1/2</code>), аргументы, условия, <code>while read</code>, функции, <code>set -euo pipefail</code>, <code>trap</code> и правило «когда Bash, а когда Python».</li>
  <li><strong>Файлы и диски:</strong> <code>inode</code> (<code>stat</code>, <code>df -i</code>), жёсткие vs мягкие ссылки, <code>lsblk</code>/<code>blkid</code>/<code>mkfs</code>, <code>mount</code>, <code>/etc/fstab</code>, <code>df</code> vs <code>du</code>, <code>lsof +L1</code>, <code>tar</code>.</li>
  <li><strong>Пользователи и права:</strong> <code>sudo</code>/<code>visudo</code>, <code>rwx</code>, <code>umask</code>, спецбиты (<code>SUID</code>, <code>SGID</code>, <code>Sticky</code>), ACL (<code>setfacl</code>), Capabilities (<code>setcap</code>).</li>
  <li><strong>Процессы и службы:</strong> <code>/proc/&lt;PID&gt;</code>, сигналы (<code>SIGHUP</code>/<code>SIGTERM</code>/<code>SIGKILL</code>), <code>PID 1</code>, зомби/сироты, <code>systemd</code> + <code>journalctl</code>, <code>UTC</code>/NTP, <code>cron</code>.</li>
  <li><strong>Сеть, SSH и ресурсы:</strong> <code>ip</code>, DNS, <code>traceroute</code>/<code>mtr</code>, <code>ss</code>/<code>nc</code>, SSH-ключи/<code>scp</code>/<code>rsync</code>/hardening, <code>nftables</code>, CPU (<code>load average</code>, <code>renice</code>), RAM (<code>available</code> vs <code>cache</code>, swap), I/O (<code>%iowait</code>, <code>iostat</code>, <code>vmstat</code>), <code>ulimit</code>, <code>cgroups</code> и OOM.</li>
</ol>

<div class="callout callout-info">
  <strong>Быстрый чек-лист при инциденте (за 60 секунд):</strong>
  <code>uptime</code> → <code>free -m</code> → <code>vmstat 1 3</code> → <code>df -h</code> &amp; <code>df -i</code> → <code>ss -tulpn</code> → <code>lsof +L1</code> → <code>dmesg -T | tail</code> → <code>journalctl -p err -n 30</code>.
</div>
""",
    "lessons": [
        {
            "slug": "linux-ports-lsof-perms",
            "title": "1.1 Порты (ss), lsof +L1, права доступа и анализ логов",
            "lab_dir": "lab-01-linux",
            "start_cmd": "docker compose up -d --build",
            "stop_cmd": "docker compose down",
            "verify_type": "compose_exec",
            "exec_service": "server",
            "verify_cmd": "/opt/verify.sh",
            "targets": ["server", "host"],
            "theory_html": """
<h3>1. Поиск занятых портов: <code>ss -tulpn</code></h3>
<p>Когда веб-приложение падает с ошибкой <code>Address already in use</code>, порт уже занят другим процессом. Команда <code>ss -tulpn</code> расшифровывается так:</p>
<ul>
  <li><code>-t</code> / <code>-u</code> — TCP и UDP сокеты;</li>
  <li><code>-l</code> — только слушающие (<code>LISTEN</code>);</li>
  <li><code>-p</code> — имя и PID процесса-владельца;</li>
  <li><code>-n</code> — числовые порты (без медленного DNS-резолвинга).</li>
</ul>

<h3>2. Почему <code>df -h</code> и <code>du -sh</code> расходятся: <code>lsof +L1</code></h3>
<p>Если лог-файл удалили через <code>rm</code>, пока приложение продолжает в него писать, имя файла исчезает из каталога (<code>du</code> его больше не видит). Но ядро не освобождает дисковые блоки до тех пор, пока процесс не закроет файловый дескриптор! Команда <code>lsof +L1</code> показывает все открытые файлы с числом жёстких ссылок меньше 1 (помечены как <code>(deleted)</code>).</p>

<h3>3. Базовые права и запуск из-под сервисного пользователя</h3>
<p>Сервисные скрипты (бэкапы, агенты) должны работать не от <code>root</code>, а от выделенного пользователя (<code>devops</code>):</p>
<ul>
  <li><code>chmod +x /opt/scripts/backup.sh</code> — разрешаем исполнение скрипта;</li>
  <li><code>chgrp devops /etc/app/config.conf &amp;&amp; chmod 640 /etc/app/config.conf</code> — даём чтение группе <code>devops</code> без открытия на запись всем;</li>
  <li><code>chown devops:devops /var/backups/app</code> — разрешаем запись бэкапов в целевой каталог.</li>
</ul>

<h3>4. Анализ логов без паники (<code>awk</code>, <code>sort</code>, <code>uniq</code>)</h3>
<pre><code>awk '$9 == 502 {c++} END {print c}' /var/log/nginx/access.log
awk '{print $1}' /var/log/nginx/access.log | sort | uniq -c | sort -nr | head -n 5</code></pre>
<p>На реальных серверах с <code>systemd</code> логи служб смотрят через <code>systemctl status nginx</code> и <code>journalctl -u nginx -n 50 --no-pager</code> (а место по inode — через <code>df -i</code>).</p>
""",
            "quiz": [
                {
                    "id": "q1",
                    "question": "Почему df -h может показывать 100% занятого места, а du -sh /* насчитывать только половину?",
                    "options": [
                        "Процесс всё ещё держит открытым удалённый файл (проверяется через lsof +L1)",
                        "Сломался DNS-сервер",
                        "В файле скрипта Windows-переносы строк CRLF"
                    ],
                    "answer": 0,
                    "explanation": "Ядро освобождает блоки файла только после закрытия всех файловых дескрипторов на него."
                },
                {
                    "id": "q2",
                    "question": "Какая команда покажет, какой процесс слушает порт 8080?",
                    "options": ["df -i | grep 8080", "ss -tulpn | grep 8080", "chmod 640 8080"],
                    "answer": 1,
                    "explanation": "ss -tulpn выводит слушающие сокеты с PID и именем процесса."
                }
            ]
        },
        {
            "slug": "linux-processes-crlf-cron",
            "title": "1.2 Процессы, симлинки, CRLF, find/jq и Cron",
            "lab_dir": "lab-01b-linux-system",
            "start_cmd": "docker compose up -d --build",
            "stop_cmd": "docker compose down",
            "verify_type": "compose_exec",
            "exec_service": "server",
            "verify_cmd": "/opt/verify.sh",
            "targets": ["server", "host"],
            "theory_html": """
<h3>1. Поиск и остановка паразитных процессов</h3>
<p>Команды <code>ps aux</code>, <code>top</code> и <code>pgrep -af &lt;имя&gt;</code> помогают быстро обнаружить процесс, нагружающий CPU. Для запуска полезного сервиса в фоне в контейнере без systemd используют <code>nohup cmd &gt;/var/log/app.log 2&gt;&amp;1 &amp;</code>.</p>

<h3>2. Битые симлинки и ловушка <code>CRLF</code> (<code>^M</code>)</h3>
<ul>
  <li><strong>Битый симлинк:</strong> если символическая ссылка ведёт на несуществующий путь, обновите её принудительно: <code>ln -sf /реальный/файл /usr/local/bin/утилита</code>.</li>
  <li><strong>Переносы строк Windows (<code>CRLF</code>):</strong> лишний символ <code>\\r</code> в конце первой строки <code>#!/bin/bash^M</code> заставляет ядро искать несуществующий интерпретатор <code>/bin/bash\\r</code>. Убирается через <code>sed -i 's/\\r$//' script.sh</code>.</li>
</ul>

<h3>3. Поиск старых файлов, архивы и <code>jq</code></h3>
<pre><code>find /var/spool/jobs -name "tmp_*.job" -mtime +7 -delete
tar -xzf /opt/incoming/release.tar.gz -C /opt/releases/
jq -r '.version' /opt/releases/manifest.json</code></pre>

<h3>4. Системные задачи в <code>/etc/cron.d/</code></h3>
<p>В отличие от <code>crontab -e</code>, в файлах <code>/etc/cron.d/*</code> <strong>обязательно указывается имя пользователя</strong> 6-м полем перед командой:</p>
<pre><code>*/5 * * * * root /opt/scripts/health_report.sh</code></pre>
<p>Также у cron минимальный <code>PATH</code>, поэтому внутри скриптов надёжнее вызывать команды по полному пути (<code>/usr/bin/curl</code>) и заранее создавать каталоги для логов.</p>
""",
            "quiz": [
                {
                    "id": "q1",
                    "question": "Что отличает файл в /etc/cron.d/ от пользовательского crontab -e?",
                    "options": [
                        "В /etc/cron.d/ между расписанием и командой обязательно указывается имя пользователя",
                        "В /etc/cron.d/ нельзя запускать bash-скрипты",
                        "В /etc/cron.d/ используется формат секунд"
                    ],
                    "answer": 0,
                    "explanation": "Системные cron-файлы в /etc/cron.d/ требуют 6-е поле с пользователем (например, root)."
                },
                {
                    "id": "q2",
                    "question": "Как быстро убрать символы \\r (CRLF) из скрипта без установки дополнительных утилит?",
                    "options": ["chmod +x script.sh", "sed -i 's/\\r$//' script.sh", "ln -sf script.sh"],
                    "answer": 1,
                    "explanation": "sed -i 's/\\r$//' удаляет возврат каретки в конце каждой строки."
                }
            ]
        },
        {
            "slug": "linux-network-debug",
            "title": "1.3 Сетевая диагностика: /etc/hosts, 127.0.0.1 vs 0.0.0.0, traceroute/nc",
            "lab_dir": "lab-01c-linux-network",
            "start_cmd": "docker compose up -d --build",
            "stop_cmd": "docker compose down",
            "verify_type": "compose_exec",
            "exec_service": "client",
            "verify_cmd": "/opt/verify.sh",
            "targets": ["client", "api", "host"],
            "theory_html": """
<h3>1. Интерфейсы, маршруты, DNS и <code>/etc/hosts</code></h3>
<ul>
  <li><code>ip addr</code> и <code>ip route</code> — проверка IP-адресов и таблицы маршрутизации.</li>
  <li><code>getent hosts &lt;имя&gt;</code> — проверяет системный резолвинг с учётом <code>/etc/hosts</code>; <code>dig &lt;имя&gt;</code> — прямой запрос к DNS-серверу из <code>/etc/resolv.conf</code>.</li>
  <li>По умолчанию (<code>/etc/nsswitch.conf</code>: <code>hosts: files dns</code>) запись в <code>/etc/hosts</code> (например, <code>127.0.0.1 api-svc</code>) перебивает настоящий IP из DNS!</li>
</ul>

<h3>2. Ловушка <code>127.0.0.1</code> vs <code>0.0.0.0</code></h3>
<p>Если серверный сокет в <code>ss -tlnp</code> привязан к <code>127.0.0.1:8000</code>, он принимает подключения <strong>только с loopback внутри своего хоста/контейнера</strong>. Внешние клиенты получат <code>Connection refused</code>. Чтобы слушать на всех интерфейсах, нужен адрес <code>0.0.0.0</code>.</p>

<h3>3. Диагностика пути и подключений (<code>traceroute</code>, <code>mtr</code>, <code>nc</code>, <code>curl</code>)</h3>
<ul>
  <li><code>traceroute &lt;host&gt;</code> / <code>mtr &lt;host&gt;</code> — показывают маршрут по промежуточным хопам и на каком узле теряются пакеты.</li>
  <li><code>nc -zv -w 2 &lt;host&gt; &lt;port&gt;</code>: <strong><code>Connection refused</code></strong> означает, что хост ответил TCP <code>RST</code> (порт закрыт), а <strong><code>Connection timed out</code></strong> — ответа нет совсем (пакеты теряются или их дропает фаервол).</li>
  <li><code>curl -fsSL</code>: <code>-f</code> возвращает ошибку при HTTP 4xx/5xx, <code>-L</code> следует за <code>301/302</code> редиректами.</li>
</ul>
""",
            "quiz": [
                {
                    "id": "q1",
                    "question": "Соседний контейнер получает Connection refused при обращении к api:8000, хотя внутри api curl localhost:8000 работает. В чём причина?",
                    "options": [
                        "Сервис внутри api слушает 127.0.0.1:8000 вместо 0.0.0.0:8000",
                        "В api закончились inode",
                        "У api-контейнера не выставлен флаг -L у curl"
                    ],
                    "answer": 0,
                    "explanation": "Привязка к 127.0.0.1 изолирует сокет от внешних сетевых интерфейсов."
                }
            ]
        },
        {
            "slug": "linux-bash-automation",
            "title": "1.4 Автоматизация на Bash: кавычки, потоки, циклы, trap и Bash vs Python",
            "lab_dir": "lab-01d-linux-bash-scripting",
            "start_cmd": "docker compose up -d --build",
            "stop_cmd": "docker compose down",
            "verify_type": "compose_exec",
            "exec_service": "server",
            "verify_cmd": "/opt/verify.sh",
            "targets": ["server", "host"],
            "theory_html": """
<h3>1. Переменные, окружение и кавычки</h3>
<ul>
  <li><code>VAR=value</code> — переменная текущей оболочки; <code>export VAR=value</code> — передаётся дочерним процессам (или глобально через <code>/etc/profile.d/*.sh</code>).</li>
  <li><strong>Одинарные кавычки <code>'$VAR'</code>:</strong> отключают раскрытие переменных и спецсимволов.</li>
  <li><strong>Двойные кавычки <code>"$VAR"</code>:</strong> раскрывают <code>$VAR</code> и <code>$(cmd)</code>, и главное — защищают от разбивки по пробелам (например, <code>cat "$REPORT"</code> для файла <code>daily summary.txt</code>).</li>
</ul>

<h3>2. Потоки ввода-вывода и конвейеры</h3>
<table>
  <thead><tr><th>Дескриптор</th><th>Поток</th><th>Примеры перенаправления</th></tr></thead>
  <tbody>
    <tr><td><code>0</code></td><td><code>stdin</code></td><td><code>&lt; file.txt</code>, вывод предыдущей команды через <code>|</code></td></tr>
    <tr><td><code>1</code></td><td><code>stdout</code></td><td><code>&gt; out.log</code> (перезаписать), <code>&gt;&gt; out.log</code> (дописать)</td></tr>
    <tr><td><code>2</code></td><td><code>stderr</code></td><td><code>2&gt; err.log</code>, объединить с stdout: <code>&gt; all.log 2&gt;&amp;1</code></td></tr>
  </tbody>
</table>

<h3>3. Сценарии, условия, циклы, функции и <code>trap</code></h3>
<ul>
  <li><strong>Аргументы и коды:</strong> <code>$0</code> (имя скрипта), <code>$1..$N</code> (аргументы), <code>$#</code> (число аргументов), <code>$?</code> (код завершения последней команды, <code>0</code> = успех).</li>
  <li><strong>Надёжный заголовок:</strong> <code>set -euo pipefail</code> останавливает скрипт при ошибке команды (<code>-e</code>), неопределённой переменной (<code>-u</code>) или ошибке внутри pipe (<code>-o pipefail</code>).</li>
  <li><strong>Гарантированная очистка:</strong> <code>trap cleanup EXIT</code> вызывает функцию <code>cleanup</code> при любом завершении (успех, ошибка, сигнал), удаляя временные lock-файлы.</li>
  <li><strong>Построчное чтение:</strong> <code>while IFS=: read -r name status; do ... done &lt; file</code>.</li>
</ul>

<h3>4. Когда Bash, а когда Python</h3>
<p><strong>Bash</strong> лучше подходит для склейки системных утилит (10–60 строк, файлы, сервисы, CI-шаги). <strong>Python</strong> выбирают, когда появляются сложный JSON/YAML, HTTP API с ретраями, структуры данных или логика длиннее ~100 строк.</p>
""",
            "quiz": [
                {
                    "id": "q1",
                    "question": "Что выведет команда NAME=DevOps; echo 'Hello, $NAME'?",
                    "options": ["Hello, DevOps", "Hello, $NAME", "Ошибку синтаксиса"],
                    "answer": 1,
                    "explanation": "Одинарные кавычки отключают подстановку переменных — нужны двойные кавычки."
                },
                {
                    "id": "q2",
                    "question": "Зачем в Bash-скриптах используют trap cleanup EXIT?",
                    "options": [
                        "Чтобы ускорить цикл while",
                        "Чтобы гарантированно выполнить очистку (удалить lock/temp файлы) при любом завершении скрипта",
                        "Чтобы перенаправить stderr в stdout"
                    ],
                    "answer": 1,
                    "explanation": "Обработчик trap ... EXIT срабатывает при нормальном выходе, ошибке или сигнале завершения."
                }
            ]
        },
        {
            "slug": "linux-files-links-packages",
            "title": "1.5 Диски, ссылки (hard/soft), пакеты (apt/dpkg), tar.bz2 и fstab",
            "lab_dir": "lab-01e-linux-files-packages-links",
            "start_cmd": "docker compose up -d --build",
            "stop_cmd": "docker compose down",
            "verify_type": "compose_exec",
            "exec_service": "server",
            "verify_cmd": "/opt/verify.sh",
            "targets": ["server", "host"],
            "theory_html": """
<h3>1. Что такое <code>inode</code> и ссылки (Hard vs Soft)</h3>
<p>В Linux имя файла и его метаданные разделены. Все метаданные (права, владелец, размер, таймстемпы и указатели на блоки на диске) хранятся в структуре <strong><code>inode</code></strong> (посмотреть через <code>stat</code> или <code>ls -li</code>).</p>
<ul>
  <li><strong>Жёсткая ссылка (<code>ln origin hard</code>):</strong> добавляет в каталог ещё одно имя, ведущее на <strong>тот же номер <code>inode</code></strong>. Удаление <code>origin</code> просто уменьшает счётчик ссылок — файл остаётся доступен через <code>hard</code>. Ограничения: нельзя на каталоги и нельзя между разными ФС.</li>
  <li><strong>Символическая ссылка (<code>ln -s target soft</code>):</strong> отдельный файл со своим <code>inode</code>, внутри которого записан путь к цели. При удалении <code>target</code> ссылка «ломается».</li>
</ul>

<h3>2. Диски, разделы и <code>/etc/fstab</code></h3>
<ul>
  <li><code>lsblk</code> — список дисков и разделов; <code>blkid</code> — UUID и тип ФС; <code>mkfs.ext4</code> — форматирование; <code>mount</code> / <code>umount</code> / <code>findmnt</code> — монтирование.</li>
  <li>Для авто-монтирования при загрузке правят <code>/etc/fstab</code> (6 колонок: <code>UUID=... /mnt/data ext4 defaults,nofail 0 2</code>; <code>ro</code> — только чтение). Перед перезагрузкой проверяйте синтаксис через <code>mount -a</code>!</li>
</ul>

<h3>3. Пакеты (<code>apt</code> / <code>dpkg</code>) и архивы (<code>tar</code>)</h3>
<ul>
  <li><code>apt update &amp;&amp; apt install -y &lt;pkg&gt;</code> (из репозиториев), <code>dpkg -i file.deb</code> (локальный пакет), <code>dpkg -L &lt;pkg&gt;</code> (какие файлы установил пакет), <code>dpkg-query -W</code>.</li>
  <li><code>tar -cjf out.tar.bz2 dir</code> (создать архив <code>bzip2</code>), <code>tar -tjf out.tar.bz2</code> (посмотреть содержимое без распаковки).</li>
</ul>
""",
            "quiz": [
                {
                    "id": "q1",
                    "question": "Что произойдёт с жёсткой ссылкой hard.txt на origin.txt, если удалить origin.txt?",
                    "options": [
                        "hard.txt станет битой ссылкой",
                        "Данные сохранятся и останутся доступны через hard.txt, пока счётчик ссылок inode > 0",
                        "Система выдаст ошибку No space left on device"
                    ],
                    "answer": 1,
                    "explanation": "Жёсткие ссылки равноправны и указывают на один и тот же inode."
                }
            ]
        },
        {
            "slug": "linux-users-sudo-acl-caps",
            "title": "1.6 Пользователи, sudo, спецбиты (SGID/Sticky), umask, ACL и Capabilities",
            "lab_dir": "lab-01f-linux-users-acl-caps",
            "start_cmd": "docker compose up -d --build",
            "stop_cmd": "docker compose down",
            "verify_type": "compose_exec",
            "exec_service": "server",
            "verify_cmd": "/opt/verify.sh",
            "targets": ["server", "host"],
            "theory_html": """
<h3>1. Пользователи, группы и безопасный <code>sudo</code></h3>
<p>Учётные записи хранятся в <code>/etc/passwd</code>, пароли — в <code>/etc/shadow</code>, группы — в <code>/etc/group</code>. Добавить пользователя в доп. группу без затирания текущих: <code>usermod -aG ops deployer</code>. Правила <code>sudo</code> добавляют в <code>/etc/sudoers.d/&lt;имя&gt;</code> строго с правами <code>0440</code> и проверкой <code>visudo -c</code>.</p>

<h3>2. Права новых файлов (<code>umask</code>) и специальные биты</h3>
<ul>
  <li><strong><code>umask</code>:</strong> биты прав, которые «вычитаются» при создании файла (из <code>666</code>) и папки (из <code>777</code>). При <code>umask 027</code> новые файлы получают <code>640</code> (нет прав у others), папки — <code>750</code>.</li>
  <li><strong>SUID (<code>4000</code>, <code>u+s</code>):</strong> программа запускается с эффективным UID её владельца.</li>
  <li><strong>SGID (<code>2000</code>, <code>g+s</code>):</strong> на директории заставляет все новые файлы внутри <strong>наследовать группу этой директории</strong>.</li>
  <li><strong>Sticky bit (<code>1000</code>, <code>+t</code>):</strong> в общей директории (<code>/tmp</code>, <code>/var/shared</code>) удалить чужой файл нельзя, даже если на папку есть <code>w</code>. Комбинация <code>chmod 3770</code> = SGID + Sticky + <code>rwxrwx---</code>.</li>
</ul>

<h3>3. ACL (<code>setfacl</code>/<code>getfacl</code>) и Capabilities (<code>setcap</code>/<code>getcap</code>)</h3>
<ul>
  <li><strong>ACL:</strong> позволяют выдать права конкретному пользователю, не меняя владельца и основную группу: <code>setfacl -m u:auditor:r /etc/app/secret.db</code>.</li>
  <li><strong>Capabilities:</strong> разбивают всемогущество <code>root</code> на точечные привилегии. Например, <code>setcap cap_net_bind_service=+ep /opt/bin/py-web</code> разрешает бинарнику слушать порты <code>&lt; 1024</code> без прав <code>root</code>.</li>
</ul>
""",
            "quiz": [
                {
                    "id": "q1",
                    "question": "Зачем в общей директории /var/shared устанавливают Sticky bit (chmod +t)?",
                    "options": [
                        "Чтобы запретить пользователям удалять чужие файлы внутри этой директории",
                        "Чтобы разрешить бинарнику слушать порт 80",
                        "Чтобы скрыть файлы от root"
                    ],
                    "answer": 0,
                    "explanation": "Sticky bit позволяет удалить файл в общей папке только его владельцу или root."
                },
                {
                    "id": "q2",
                    "question": "Какая capability позволяет обычному пользователю запускать сервис на привилегированном 80-м порту?",
                    "options": ["cap_sys_admin", "cap_net_bind_service", "cap_chown"],
                    "answer": 1,
                    "explanation": "cap_net_bind_service разрешает привязку к TCP/UDP портам ниже 1024."
                }
            ]
        },
        {
            "slug": "linux-signals-zombies-systemd",
            "title": "1.7 Сигналы, PID 1, зомби/сироты, systemd-юниты, время и лимиты",
            "lab_dir": "lab-01g-linux-processes-systemd-limits",
            "start_cmd": "docker compose up -d --build",
            "stop_cmd": "docker compose down",
            "verify_type": "compose_exec",
            "exec_service": "server",
            "verify_cmd": "/opt/verify.sh",
            "targets": ["server", "host"],
            "theory_html": """
<h3>1. Сигналы завершения и горячего перезапуска</h3>
<table>
  <thead><tr><th>Сигнал</th><th>Номер</th><th>Назначение</th></tr></thead>
  <tbody>
    <tr><td><code>SIGHUP</code></td><td><code>1</code></td><td>Перечитать конфигурацию без перезапуска (PID процесса сохраняется)</td></tr>
    <tr><td><code>SIGINT</code></td><td><code>2</code></td><td>Прерывание с клавиатуры (<code>Ctrl+C</code>)</td></tr>
    <tr><td><code>SIGTERM</code></td><td><code>15</code></td><td>Мягкое завершение по умолчанию в <code>kill &lt;PID&gt;</code> (можно перехватить)</td></tr>
    <tr><td><code>SIGKILL</code></td><td><code>9</code></td><td>Немедленное снятие ядром (<code>kill -9</code>, перехватить нельзя)</td></tr>
  </tbody>
</table>

<h3>2. Загрузка Linux, <code>PID 1</code>, зомби (<code>Z</code>) и сироты</h3>
<p>Первым процессом пространства пользователя ядро запускает <strong><code>PID 1</code></strong> (обычно <code>systemd</code>). Когда родительский процесс умирает раньше потомка, потомок становится <strong>сиротой</strong> и его усыновляет <code>PID 1</code>. Если же потомок уже завершился, а живой родитель (<code>PPID</code>) забыл вызвать <code>wait()</code>, потомок зависает в состоянии <strong>зомби (<code>Z</code>)</strong>. На зомби не действует <code>kill -9</code> — нужно завершить его родителя (<code>PPID</code>).</p>

<h3>3. <code>systemd</code>-юниты, журналы, время и <code>ulimit</code></h3>
<ul>
  <li>Юнит <code>/etc/systemd/system/*.service</code> состоит из <code>[Unit]</code>, <code>[Service]</code> (<code>User=</code>, <code>ExecStart=</code>, <code>Restart=on-failure</code>, <code>LimitNOFILE=65536</code>) и <code>[Install]</code> (<code>WantedBy=multi-user.target</code>). После правок выполняют <code>systemctl daemon-reload</code>.</li>
  <li>Журналы смотрят через <code>journalctl -u &lt;svc&gt; -f</code> или <code>journalctl -p err</code>.</li>
  <li>Серверы в продакшене переводят в <strong>UTC</strong> (<code>timedatectl</code> / <code>/etc/localtime</code>) и синхронизируют через NTP (<code>chrony</code>).</li>
  <li>Лимит открытых файлов (<code>nofile</code>, ошибка <em>Too many open files</em>) задаётся в <code>/etc/security/limits.d/*.conf</code> и <code>LimitNOFILE=</code> в systemd.</li>
</ul>
""",
            "quiz": [
                {
                    "id": "q1",
                    "question": "Почему kill -9 не убирает процесс в состоянии Z (zombie)?",
                    "options": [
                        "Процесс уже мёртв; нужно завершить его родительский процесс (PPID), который не вызывает wait()",
                        "У процесса не хватает capability",
                        "Нужно сначала поменять часовой пояс на UTC"
                    ],
                    "answer": 0,
                    "explanation": "Зомби — это лишь запись в таблице процессов, освобождает её только родитель (или init после смерти родителя)."
                }
            ]
        },
        {
            "slug": "linux-ssh-nftables",
            "title": "1.8 SSH (ключи, ~/.ssh/config, scp/rsync, hardening) и файрвол nftables",
            "lab_dir": "lab-01h-linux-ssh-nftables",
            "start_cmd": "chmod +x setup.sh && ./setup.sh && docker compose up -d --build",
            "stop_cmd": "docker compose down",
            "verify_type": "compose_exec",
            "exec_service": "workstation",
            "verify_cmd": "/opt/verify.sh",
            "targets": ["workstation", "prod-srv", "host"],
            "theory_html": """
<h3>1. Подлинность сервера и аутентификация по SSH-ключу</h3>
<ul>
  <li>При первом подключении клиент проверяет отпечаток хоста и записывает его в <code>~/.ssh/known_hosts</code> (защита от подмены сервера).</li>
  <li>Публичный ключ (<code>.pub</code>) кладётся на сервер в <code>~/.ssh/authorized_keys</code>, приватный хранится у клиента.</li>
  <li><strong>Критичные права:</strong> <code>700</code> на <code>~/.ssh</code>, <code>600</code> на приватный ключ и <code>~/.ssh/config</code>. При более широких правах OpenSSH выдаст <code>UNPROTECTED PRIVATE KEY FILE</code>.</li>
</ul>

<h3>2. Передача файлов (<code>scp</code> / <code>rsync</code>) и защита <code>sshd</code></h3>
<ul>
  <li><code>scp file.txt prod-app:/home/ops/</code> — разовое копирование по SSH.</li>
  <li><code>rsync -avz ./dist/ prod-app:/var/www/</code> — инкрементальная синхронизация только изменившихся частей файлов.</li>
  <li><strong>Hardening <code>/etc/ssh/sshd_config</code>:</strong> запретить пароль (<code>PasswordAuthentication no</code>) и прямой вход под root (<code>PermitRootLogin no</code>), проверить синтаксис через <code>sshd -t</code> и перезагрузить демон (<code>SIGHUP</code> / <code>systemctl reload sshd</code>). Отладка: <code>ssh -vvv</code>.</li>
</ul>

<h3>3. Файрвол <code>nftables</code> и безопасное применение</h3>
<p><code>nftables</code> — современный файрвол ядра Linux (пришёл на смену <code>iptables</code>). В цепочке <code>input</code> с <code>policy drop</code> обязательно оставляют <code>ct state established,related accept</code>, <code>iifname "lo" accept</code> и порт SSH. Перед применением <strong>всегда</strong> проверяйте синтаксис через <code>nft -c -f /etc/nftables.conf</code>!</p>
""",
            "quiz": [
                {
                    "id": "q1",
                    "question": "Какие минимально безопасные права требует OpenSSH на приватный ключ ~/.ssh/id_ed25519?",
                    "options": ["644", "600 (только владелец)", "777"],
                    "answer": 1,
                    "explanation": "При правах шире 600 OpenSSH отказывается использовать приватный ключ."
                },
                {
                    "id": "q2",
                    "question": "Какой командой проверить синтаксис файла правил nftables перед его применением?",
                    "options": ["nft -c -f /etc/nftables.conf", "visudo -c", "sshd -t"],
                    "answer": 0,
                    "explanation": "Флаг -c (--check) выполняет проверку правил без их активации."
                }
            ]
        },
        {
            "slug": "linux-text-xargs-tee-inode",
            "title": "1.9 Поиск и текст (find, xargs, tee, sed, awk), нехватка inode и FHS",
            "lab_dir": "lab-01i-linux-text-storage",
            "start_cmd": "docker compose up -d --build",
            "stop_cmd": "docker compose down",
            "verify_type": "compose_exec",
            "exec_service": "server",
            "verify_cmd": "/opt/verify.sh",
            "targets": ["server", "host"],
            "theory_html": """
<h3>1. Терминал, оболочка, справка и иерархия FHS</h3>
<ul>
  <li><code>type cd</code> покажет, что <code>cd</code> — встроенная команда оболочки (<code>builtin</code>), а <code>which</code> / <code>type ls</code> укажет путь к внешнему бинарнику.</li>
  <li>В иерархии FHS конфиги лежат в <code>/etc</code>, логи и очереди — в <code>/var</code> (<code>/var/log</code>), сторонние приложения — в <code>/opt</code>, информация ядра и процессов — в <code>/proc</code> и <code>/sys</code>.</li>
</ul>

<h3>2. Конвейеры <code>find + tee + xargs</code>, правка <code>sed</code> и подсчёт <code>awk</code></h3>
<ul>
  <li><code>tee file.txt</code> раздваивает поток: пишет и в файл, и дальше в <code>stdout</code> (удобно логировать, что именно удаляется).</li>
  <li><code>xargs</code> превращает строки из <code>stdin</code> в аргументы команды (<code>find ... | xargs rm -f</code>).</li>
  <li><code>sed -i 's|http://|https://|g; /^#/d' file.conf</code> правит файл на месте по регулярному выражению.</li>
  <li><code>awk -F, 'NR &gt; 1 {sum += $3} END {print sum}' data.csv</code> агрегирует колонки CSV/логов.</li>
</ul>

<h3>3. Реальная нехватка <code>inode</code> (<code>df -i</code>)</h3>
<p>Каждый файл (даже размером 0 байт) расходует 1 <code>inode</code>. Миллионы пустых файлов-сессий или мелких писем могут исчерпать 100% <code>IUse%</code> в <code>df -i</code> при почти пустом диске в гигабайтах. Очистка делается через <code>find /dir -name "..." -delete</code>.</p>
""",
            "quiz": [
                {
                    "id": "q1",
                    "question": "Что делает утилита tee в конвейере cmd1 | tee log.txt | cmd2?",
                    "options": [
                        "Удаляет дубликаты строк",
                        "Сохраняет поток в log.txt и одновременно передаёт его дальше в cmd2",
                        "Объединяет stdout и stderr"
                    ],
                    "answer": 1,
                    "explanation": "tee работает как Т-образный разветвитель потока: пишет в файл и дублирует вывод в stdout."
                }
            ]
        },
        {
            "slug": "linux-resources-proc-cgroups-oom",
            "title": "1.10 Диагностика ресурсов: /proc/<PID>, CPU/renice, RAM/Swap, I/O, cgroups и OOM",
            "lab_dir": "lab-01j-linux-resources-cgroups",
            "start_cmd": "docker compose up -d --build",
            "stop_cmd": "docker compose down",
            "verify_type": "compose_exec",
            "exec_service": "server",
            "verify_cmd": "/opt/verify.sh",
            "targets": ["server", "host"],
            "theory_html": """
<h3>1. Инспекция живого процесса через <code>/proc/&lt;PID&gt;</code></h3>
<p>Не перезапуская сервис, можно узнать его реальное состояние в каталоге ядра <code>/proc/&lt;PID&gt;/</code>:</p>
<ul>
  <li><code>tr '\\0' '\\n' &lt; /proc/$PID/environ</code> — переменные окружения, с которыми он был запущен;</li>
  <li><code>readlink /proc/$PID/cwd</code> — текущая рабочая директория;</li>
  <li><code>ls -l /proc/$PID/fd</code> — все открытые файлы и сокеты.</li>
</ul>

<h3>2. CPU: <code>Load Average</code>, <code>nproc</code> и <code>nice</code>/<code>renice</code></h3>
<p><strong>Load Average</strong> (<code>uptime</code>, <code>/proc/loadavg</code>) — среднее число процессов, готовых к работе (<code>R</code>) или ждущих диск (<code>D</code>) за 1, 5 и 15 минут. Сравнивайте его с числом ядер (<code>nproc</code>): на 4 ядрах <code>LA = 8.0</code> означает двукратную перегрузку очереди. Приоритет CPU меняют от <code>-20</code> (высший) до <code>+19</code> (низший) через <code>renice +15 -p &lt;PID&gt;</code>.</p>

<h3>3. Оперативная память (<code>available</code> vs <code>free</code>), Swap и I/O</h3>
<ul>
  <li>В <code>free -m</code> свободная RAM уходит под дисковый кэш (<code>buff/cache</code>), но ядро отдаст её при первом требовании — ориентируйтесь на столбец <strong><code>available</code></strong>.</li>
  <li><code>vmstat 1 3</code> показывает переключения контекста, активный swap (<code>si</code>/<code>so</code>) и ожидание диска (<code>wa</code> = <code>%iowait</code>). Детальнее диски смотрят через <code>iostat -xz 1</code> и <code>iotop</code>.</li>
</ul>

<h3>4. <code>cgroups v2</code> и OOM Killer (<code>oom_score_adj</code>)</h3>
<p>Контейнеры Docker и поды Kubernetes изолируются по ресурсам через <strong>cgroups</strong> (<code>/sys/fs/cgroup/memory.max</code>, <code>cpu.max</code>). При полном исчерпании памяти срабатывает <strong>OOM Killer</strong> (<code>SIGKILL</code> / Exit Code <code>137</code>), выбирая процесс с максимальным <code>/proc/&lt;PID&gt;/oom_score</code>. Управляя <code>/proc/&lt;PID&gt;/oom_score_adj</code> (от <code>-1000</code> защита до <code>+1000</code> первая жертва), можно защитить БД и пожертвовать фоновым воркером.</p>
""",
            "quiz": [
                {
                    "id": "q1",
                    "question": "На какой столбец вывода команды free -m нужно смотреть, чтобы понять, сколько памяти реально доступно приложениям?",
                    "options": ["free", "available", "shared"],
                    "answer": 1,
                    "explanation": "Столбец available учитывает и свободную память, и освобождаемый кэш (buff/cache)."
                },
                {
                    "id": "q2",
                    "question": "Где внутри современного Linux-контейнера (cgroups v2) можно прочитать жёсткий лимит оперативной памяти в байтах?",
                    "options": ["/sys/fs/cgroup/memory.max", "/etc/fstab", "/proc/loadavg"],
                    "answer": 0,
                    "explanation": "Файл /sys/fs/cgroup/memory.max в cgroups v2 содержит лимит памяти текущей контрольной группы."
                }
            ]
        }
    ]
}
