MODULE = {
    "id": "kubernetes",
    "order": 7,
    "title": "Модуль 7. Kubernetes (k3d и kubectl)",
    "description": "Pod, Deployment, Service, Ingress, ConfigMap, Secret, Probes, Resources, InitContainer, Job и PVC.",
    "theory_overview": """
<h2>Архитектура доставки трафика в Kubernetes</h2>
<p>Цепочка объектов: <strong>Ingress</strong> (L7 Host/Path) → <strong>Service</strong> (стабильный IP + selector) → <strong>Endpoints</strong> (только Ready поды) → <strong>Deployment / Pods</strong>.</p>
<div class="callout callout-info">
  <strong>Главные команды диагностики:</strong> <code>kubectl get all</code>, <code>kubectl describe pod</code>, <code>kubectl logs deploy/...</code>, <code>kubectl get endpoints</code>.
</div>
""",
    "lessons": [
        {
            "slug": "k8s-pod-deploy-svc-ingress",
            "title": "7.1 ImagePullBackOff, CrashLoopBackOff, Service Endpoints и Ingress",
            "lab_dir": "lab-07-kubernetes",
            "start_cmd": "chmod +x setup.sh verify.sh cleanup.sh && ./setup.sh",
            "stop_cmd": "./cleanup.sh",
            "verify_type": "host",
            "verify_cmd": "./verify.sh",
            "targets": ["host"],
            "theory_html": """
<h3>Типичные поломки в Kubernetes</h3>
<ul>
  <li><strong><code>ImagePullBackOff</code>:</strong> неверный тег или недоступный образ.</li>
  <li><strong><code>CrashLoopBackOff</code>:</strong> процесс падает после старта (смотрите <code>kubectl logs</code>).</li>
  <li><strong>Пустые <code>Endpoints</code>:</strong> не совпадают <code>selector</code> сервиса и <code>labels</code> подов.</li>
</ul>
""",
            "quiz": [
                {
                    "id": "q1",
                    "question": "Поды запущены (Running 1/1), но kubectl get endpoints web-svc показывает <none>. Что проверять в первую очередь?",
                    "options": [
                        "Совпадение selector в Service с labels у подов (kubectl get pods --show-labels)",
                        "Версию Docker на хосте",
                        "Размер PersistentVolumeClaim"
                    ],
                    "answer": 0,
                    "explanation": "Service находит поды строго по совпадению меток selector и pod labels."
                }
            ]
        },
        {
            "slug": "k8s-probes-resources-secrets",
            "title": "7.2 ReadinessProbe, OOMKilled, Pending (CPU) и Secret",
            "lab_dir": "lab-07b-k8s-probes-resources",
            "start_cmd": "chmod +x setup.sh verify.sh cleanup.sh && ./setup.sh",
            "stop_cmd": "./cleanup.sh",
            "verify_type": "host",
            "verify_cmd": "./verify.sh",
            "targets": ["host"],
            "theory_html": """
<h3><code>readinessProbe</code>, <code>requests</code>/<code>limits</code> и <code>Secret</code></h3>
<p>Провал <code>readinessProbe</code> переводит под в <code>Running 0/1</code> и отключает от <code>Service</code>. Завышенные <code>requests</code> вызывают <code>Pending</code>, нехватка <code>limits.memory</code> — <code>OOMKilled</code> (137), а неверный ключ в <code>secretKeyRef</code> — <code>CreateContainerConfigError</code>.</p>
""",
            "quiz": [
                {
                    "id": "q1",
                    "question": "Какой ресурс (requests или limits) вызывает статус Pending при нехватке свободных CPU на нодах кластера?",
                    "options": ["requests", "limits", "readinessProbe"],
                    "answer": 0,
                    "explanation": "kube-scheduler подбирает ноду на основании resources.requests."
                }
            ]
        },
        {
            "slug": "k8s-init-configmap-job-pvc",
            "title": "7.3 InitContainer, ConfigMap mount, Job и PVC (local-path)",
            "lab_dir": "lab-07c-k8s-storage-jobs",
            "start_cmd": "chmod +x setup.sh verify.sh cleanup.sh && ./setup.sh",
            "stop_cmd": "./cleanup.sh",
            "verify_type": "host",
            "verify_cmd": "./verify.sh",
            "targets": ["host"],
            "theory_html": """
<h3><code>InitContainer</code>, <code>Job</code> и <code>PVC</code></h3>
<p><code>initContainers</code> выполняются до старта основного контейнера. Поля <code>spec.template</code> у <code>Job</code> и <code>storageClassName</code> у <code>PVC</code> неизменяемы — при обновлении их нужно удалить и применить заново. В <code>k3d</code> используется StorageClass <code>local-path</code>.</p>
""",
            "quiz": [
                {
                    "id": "q1",
                    "question": "Вы изменили command в манифесте существующей Job и сделали kubectl apply, но Kubernetes выдал ошибку immutable field. Что делать?",
                    "options": [
                        "Удалить старую Job (kubectl delete job ...) и применить заново",
                        "Увеличить limits.memory",
                        "Переключить Ingress"
                    ],
                    "answer": 0,
                    "explanation": "Шаблон подов в Job и storageClassName в PVC неизменяемы после создания — ресурс нужно пересоздать."
                }
            ]
        }
    ]
}

