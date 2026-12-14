MODULE = {
    "id": "networking",
    "order": 2,
    "title": "Модуль 2. Сети: NAT, приватные адреса и Nginx",
    "description": "Приватные подсети (RFC 1918), SNAT/MASQUERADE, DNAT, обратное проксирование Nginx, TLS, лимиты и балансировка.",
    "theory_overview": """
<h2>Как работают сети в облаках, Docker и Kubernetes</h2>
<p>Понимание адресации, NAT и HTTP-проксирования закрывает большую часть сетевых инцидентов: почему контейнер не видит базу, откуда берётся <code>502 Bad Gateway</code>, как пробрасываются порты наружу и почему бэкенд видит IP балансировщика вместо IP клиента.</p>

<div class="callout callout-info">
  <strong>Ключевые концепции модуля:</strong>
  <ul>
    <li><strong>Публичные и приватные IP (RFC 1918):</strong> внутренние сети используют немаршрутизируемые в интернете диапазоны (<code>10.0.0.0/8</code>, <code>172.16.0.0/12</code>, <code>192.168.0.0/16</code>).</li>
    <li><strong>NAT (Network Address Translation):</strong> подмена IP-адреса и порта в заголовке пакета при прохождении через маршрутизатор/шлюз (<strong>SNAT/MASQUERADE</strong> для выхода наружу, <strong>DNAT</strong> для проброса портов внутрь).</li>
    <li><strong>Reverse Proxy (Nginx):</strong> принимает клиентский HTTP/HTTPS трафик на 80/443 порту, терминирует TLS, балансирует запросы по <code>upstream</code>-пулам и защищает бэкенды.</li>
  </ul>
</div>
""",
    "lessons": [
        {
            "slug": "nat-i-privatnye-adresa",
            "title": "2.1 NAT и приватные адреса (RFC 1918, SNAT, DNAT)",
            "lab_dir": "lab-02d-nat-private-ips",
            "start_cmd": "docker compose up -d --build",
            "stop_cmd": "docker compose down",
            "verify_type": "host",
            "verify_cmd": "./verify.sh",
            "targets": ["router", "client", "external", "host"],
            "interactive_sim": "nat",
            "theory_html": """
<h3>1. Зачем нужны приватные адреса (RFC 1918)</h3>
<p>В протоколе IPv4 около 4,3 млрд адресов (<code>2<sup>32</sup></code>). Чтобы не тратить публичные адреса на каждый внутренний сервер или контейнер, стандарт <strong>RFC 1918</strong> выделил три приватных диапазона. Они <strong>не маршрутизируются в публичном интернете</strong>.</p>

<table>
  <thead>
    <tr><th>Диапазон (CIDR)</th><th>Начало — конец</th><th>Кол-во адресов</th><th>Где чаще всего встречается</th></tr>
  </thead>
  <tbody>
    <tr><td><code>10.0.0.0/8</code></td><td>10.0.0.0 — 10.255.255.255</td><td>16 777 216</td><td>Облачные VPC, Kubernetes Pods/Services</td></tr>
    <tr><td><code>172.16.0.0/12</code></td><td>172.16.0.0 — 172.31.255.255</td><td>1 048 576</td><td>Сети Docker bridge по умолчанию</td></tr>
    <tr><td><code>192.168.0.0/16</code></td><td>192.168.0.0 — 192.168.255.255</td><td>65 536</td><td>Домашние роутеры, офисные локальные сети</td></tr>
  </tbody>
</table>

<p><strong>Ещё два важных спецдиапазона:</strong></p>
<ul>
  <li><code>127.0.0.0/8</code> (обычно <code>127.0.0.1</code>) — <strong>Loopback</strong>, трафик внутри самого хоста.</li>
  <li><code>100.64.0.0/10</code> (RFC 6598) — <strong>CGNAT</strong> (Carrier-Grade NAT), используется интернет-провайдерами и overlay-VPN.</li>
</ul>

<h3>2. Как работает NAT (Network Address Translation)</h3>
<p>Если у сервера или контейнера приватный IP (<code>10.10.20.10</code>), внешний сервер <code>172.30.0.50</code> не знает маршрута обратно в приватную подсеть. Пограничный маршрутизатор использует <strong>NAT</strong> и запоминает активные трансляции в таблице <strong>conntrack</strong>.</p>

<div class="diagram-box">
  <svg viewBox="0 0 760 210" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Схема работы SNAT и DNAT">
    <rect x="12" y="24" width="170" height="72" rx="10" fill="#181c24" stroke="#3b82f6" stroke-width="1.5"/>
    <text x="97" y="52" fill="#e5e7eb" font-size="13" font-weight="700" text-anchor="middle">LAN Client</text>
    <text x="97" y="72" fill="#93c5fd" font-size="12" text-anchor="middle">10.10.20.10 (Private)</text>

    <rect x="285" y="16" width="190" height="176" rx="12" fill="#161b22" stroke="#10b981" stroke-width="1.8"/>
    <text x="380" y="42" fill="#34d399" font-size="14" font-weight="700" text-anchor="middle">NAT Router</text>
    <text x="380" y="64" fill="#9ca3af" font-size="11" text-anchor="middle">LAN: 10.10.20.2 | WAN: 172.30.0.2</text>
    <rect x="303" y="80" width="154" height="44" rx="6" fill="#0f172a" stroke="#334155"/>
    <text x="380" y="99" fill="#f8fafc" font-size="11" font-weight="600" text-anchor="middle">POSTROUTING (SNAT)</text>
    <text x="380" y="114" fill="#94a3b8" font-size="10" text-anchor="middle">src 10.10.20.10 -&gt; 172.30.0.2</text>
    <rect x="303" y="134" width="154" height="44" rx="6" fill="#0f172a" stroke="#334155"/>
    <text x="380" y="153" fill="#f8fafc" font-size="11" font-weight="600" text-anchor="middle">PREROUTING (DNAT)</text>
    <text x="380" y="168" fill="#94a3b8" font-size="10" text-anchor="middle">dst :9090 -&gt; 10.10.20.10:8000</text>

    <rect x="578" y="24" width="170" height="72" rx="10" fill="#181c24" stroke="#f59e0b" stroke-width="1.5"/>
    <text x="663" y="52" fill="#e5e7eb" font-size="13" font-weight="700" text-anchor="middle">External Server</text>
    <text x="663" y="72" fill="#fcd34d" font-size="12" text-anchor="middle">172.30.0.50:8080</text>

    <line x1="182" y1="54" x2="285" y2="95" stroke="#3b82f6" stroke-width="2"/>
    <polygon points="285,95 275,88 278,98" fill="#3b82f6"/>
    <line x1="475" y1="95" x2="578" y2="54" stroke="#10b981" stroke-width="2"/>
    <polygon points="578,54 567,53 571,62" fill="#10b981"/>

    <line x1="578" y1="154" x2="475" y2="154" stroke="#f59e0b" stroke-width="2" stroke-dasharray="5,3"/>
    <polygon points="475,154 484,149 484,159" fill="#f59e0b"/>
    <line x1="285" y1="154" x2="182" y2="85" stroke="#f59e0b" stroke-width="2" stroke-dasharray="5,3"/>
    <polygon points="182,85 188,94 194,86" fill="#f59e0b"/>
  </svg>
</div>

<h3>3. Три главных вида NAT в Linux и облаках</h3>
<ul>
  <li><strong>SNAT (Source NAT) / MASQUERADE:</strong> подменяет <em>адрес отправителя</em> (<code>src IP</code>) у исходящих пакетов в цепочке <code>POSTROUTING</code>.</li>
  <li><strong>PAT (Port Address Translation / NAPT):</strong> подменяет также исходный порт, позволяя множеству клиентов выходить через 1 внешний IP.</li>
  <li><strong>DNAT (Destination NAT / Port Forwarding):</strong> подменяет <em>адрес и порт назначения</em> (<code>dst IP:port</code>) в цепочке <code>PREROUTING</code> — так работают проброс портов и <code>docker run -p 8080:80</code>.</li>
</ul>

<div class="callout callout-warn">
  <strong>Команды <code>iptables</code> в практике:</strong>
  <pre><code>iptables -t nat -A POSTROUTING -s 10.10.20.0/24 -d 172.30.0.0/24 -j MASQUERADE
iptables -t nat -A PREROUTING -d 172.30.0.2 -p tcp --dport 9090 -j DNAT --to-destination 10.10.20.10:8000
iptables -t nat -L -n -v</code></pre>
</div>
""",
            "quiz": [
                {
                    "id": "q1",
                    "question": "Какой из перечисленных IP-адресов относится к приватному диапазону RFC 1918?",
                    "options": ["172.32.10.5", "172.20.15.4", "100.64.5.10"],
                    "answer": 1,
                    "explanation": "Диапазон 172.16.0.0/12 охватывает адреса 172.16.0.0 — 172.31.255.255."
                },
                {
                    "id": "q2",
                    "question": "Какой тип NAT используется для проброса порта 9090 роутера на внутренний сервис 10.10.20.10:8000?",
                    "options": ["SNAT / MASQUERADE в POSTROUTING", "DNAT в PREROUTING", "Loopback NAT"],
                    "answer": 1,
                    "explanation": "Для проброса входящего трафика внутрь приватной сети используется Destination NAT (DNAT) в цепочке PREROUTING."
                },
                {
                    "id": "q3",
                    "question": "Почему без SNAT/MASQUERADE клиент 10.10.20.10 не получает ответ от внешнего сервера 172.30.0.50?",
                    "options": [
                        "Внешний сервер не имеет маршрута обратно в приватную подсеть 10.10.20.0/24",
                        "Протокол HTTP запрещает приватные IP-адреса",
                        "Пакеты без SNAT не проходят через порт 8080"
                    ],
                    "answer": 0,
                    "explanation": "SNAT подменяет src на внешний IP роутера (172.30.0.2), куда внешний сервер уже умеет отвечать."
                }
            ]
        },
        {
            "slug": "nginx-reverse-proxy",
            "title": "2.2 Nginx: Reverse Proxy, 502, proxy_pass и заголовки",
            "lab_dir": "lab-02-nginx",
            "start_cmd": "docker compose up -d --build",
            "stop_cmd": "docker compose down",
            "verify_type": "compose_exec",
            "exec_service": "proxy",
            "verify_cmd": "/opt/verify.sh",
            "targets": ["proxy", "api-backend", "host"],
            "theory_html": """
<h3>Почему возникает <code>502 Bad Gateway</code></h3>
<p><code>502</code> означает, что Nginx не смог получить валидный ответ от upstream-бэкенда: неверный порт, неверное DNS-имя сервиса или бэкенд упал. Всегда начинайте с <code>/var/log/nginx/error.log</code>.</p>

<h3>Слэш в <code>proxy_pass</code></h3>
<ul>
  <li><code>proxy_pass http://api-backend:9000;</code> (без слэша) — на бэкенд уйдёт полный путь <code>/v1/users</code>.</li>
  <li><code>proxy_pass http://api-backend:9000/;</code> (со слэшем) — префикс <code>/v1/</code> отрезается, уходит <code>/users</code>.</li>
</ul>

<h3>Заголовки клиента и виртуальные хосты</h3>
<pre><code>proxy_set_header Host $host;
proxy_set_header X-Real-IP $remote_addr;
proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;</code></pre>
""",
            "quiz": [
                {
                    "id": "q1",
                    "question": "В location /v1/ указано proxy_pass http://backend:9000/; (со слэшем). Какой путь получит backend при запросе /v1/users?",
                    "options": ["/v1/users", "/users", "/v1//users"],
                    "answer": 1,
                    "explanation": "Наличие URI (/) в proxy_pass заменяет совпавший префикс location (/v1/) на /."
                }
            ]
        },
        {
            "slug": "nginx-tls-timeouts-limits",
            "title": "2.3 Nginx: TLS/HTTPS, 413, 504 и статика (alias)",
            "lab_dir": "lab-02b-nginx-tls-limits",
            "start_cmd": "docker compose up -d --build",
            "stop_cmd": "docker compose down",
            "verify_type": "compose_exec",
            "exec_service": "proxy",
            "verify_cmd": "/opt/verify.sh",
            "targets": ["proxy", "backend", "host"],
            "theory_html": """
<h3>Коды ошибок проксирования: <code>413</code> и <code>504</code></h3>
<ul>
  <li><strong><code>413 Request Entity Too Large</code>:</strong> размер тела запроса превышает <code>client_max_body_size</code> (по умолчанию <code>1m</code>).</li>
  <li><strong><code>504 Gateway Timeout</code>:</strong> бэкенд не уложился в <code>proxy_read_timeout</code>.</li>
</ul>

<h3>Терминация TLS и <code>alias</code> vs <code>root</code></h3>
<p>HTTP на 80 порту делает редирект <code>return 301 https://$host$request_uri;</code>, а <code>listen 443 ssl;</code> расшифровывает TLS. Для статики <code>alias /var/www/static/;</code> подменяет префикс <code>location</code>, а <code>root</code> дописывает его.</p>
""",
            "quiz": [
                {
                    "id": "q1",
                    "question": "Пользователь загружает файл 2 МБ и получает 413 Request Entity Too Large. Какая директива это решает?",
                    "options": ["proxy_read_timeout 10s;", "client_max_body_size 10m;", "keepalive_timeout 65;"],
                    "answer": 1,
                    "explanation": "client_max_body_size задаёт максимально допустимый размер тела запроса клиента."
                }
            ]
        },
        {
            "slug": "nginx-upstream-ratelimit",
            "title": "2.4 Nginx: Upstream-балансировка, Rate Limit, ACL и Gzip",
            "lab_dir": "lab-02c-nginx-lb-security",
            "start_cmd": "docker compose up -d --build",
            "stop_cmd": "docker compose down",
            "verify_type": "compose_exec",
            "exec_service": "proxy",
            "verify_cmd": "/opt/verify.sh",
            "targets": ["proxy", "backend-1", "backend-2", "host"],
            "theory_html": """
<h3>Балансировка через <code>upstream</code> и защита</h3>
<ul>
  <li><code>upstream app_pool { server backend-1:9000; server backend-2:9000; }</code> распределяет запросы (Round Robin), а <code>max_fails</code>/<code>fail_timeout</code> отсекают сбойные ноды.</li>
  <li><strong>Rate Limiting:</strong> <code>limit_req_zone</code> + <code>limit_req</code> + <code>limit_req_status 429;</code>.</li>
  <li><strong>ACL:</strong> <code>allow 127.0.0.1; deny all;</code> отдаёт <code>403 Forbidden</code> всем внешним IP.</li>
  <li><strong>Gzip:</strong> <code>gzip on; gzip_types application/json;</code>.</li>
</ul>
""",
            "quiz": [
                {
                    "id": "q1",
                    "question": "Какой HTTP-код вернёт Nginx внешнему клиенту, если в location прописано allow 127.0.0.1; deny all;?",
                    "options": ["403 Forbidden", "404 Not Found", "502 Bad Gateway"],
                    "answer": 0,
                    "explanation": "Директива deny блокирует запрос с кодом 403 Forbidden."
                }
            ]
        }
    ]
}

