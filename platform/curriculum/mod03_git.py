MODULE = {
    "id": "git",
    "order": 3,
    "title": "Модуль 3. Git на практике",
    "description": "Разрешение конфликтов, merge vs rebase, amend, revert, reflog, cherry-pick, stash и bisect.",
    "theory_overview": """
<h2>Уверенная работа с историей Git</h2>
<p>DevOps-инженеру приходится не просто делать <code>git add / commit / push</code>, а чинить CI/CD-репозитории, разрешать конфликты, безопасно откатывать сломанные выкатки в <code>main</code> и находить регрессии.</p>

<div class="callout callout-info">
  <strong>Золотое правило общей истории:</strong>
  <ul>
    <li>В личной ветке можно переписывать историю: <code>--amend</code>, <code>rebase</code>, <code>reset --soft</code>.</li>
    <li>В общей ветке <code>main</code> историю переписывать нельзя — сломанный коммит отменяют новым коммитом через <code>git revert</code>.</li>
  </ul>
</div>
""",
    "lessons": [
        {
            "slug": "git-conflicts-amend-revert-reflog",
            "title": "3.1 Конфликты, --amend, revert и спасение через reflog",
            "lab_dir": "lab-03-git",
            "start_cmd": "./setup.sh",
            "stop_cmd": "rm -rf workspace",
            "verify_type": "host",
            "verify_cmd": "./verify.sh",
            "targets": ["host (workspace/repo)"],
            "theory_html": """
<h3>Merge-конфликты, <code>--amend</code>, <code>revert</code> и <code>reflog</code></h3>
<ul>
  <li><strong>Конфликты:</strong> уберите маркеры <code>&lt;&lt;&lt;&lt;&lt;&lt;&lt;</code> / <code>=======</code> / <code>&gt;&gt;&gt;&gt;&gt;&gt;&gt;</code>, выполните <code>git add</code> и <code>git commit</code>.</li>
  <li><strong><code>git commit --amend</code>:</strong> дописывает забытый файл или меняет сообщение последнего локального коммита.</li>
  <li><strong><code>git revert &lt;hash&gt;</code>:</strong> безопасный откат в общей ветке <code>main</code> без переписывания истории.</li>
  <li><strong><code>git reflog</code>:</strong> журнал перемещений <code>HEAD</code>, спасает после <code>git reset --hard</code>.</li>
</ul>
""",
            "quiz": [
                {
                    "id": "q1",
                    "question": "Как отменить уже опубликованный в общую ветку main коммит без перезаписи истории?",
                    "options": ["git reset --hard HEAD~1 && git push -f", "git revert <hash> && git push", "git commit --amend"],
                    "answer": 1,
                    "explanation": "git revert создаёт новый обратный коммит и не ломает историю у остальных участников команды."
                }
            ]
        },
        {
            "slug": "git-rebase-cherrypick-stash",
            "title": "3.2 Rebase, Cherry-pick, Stash и Squash (reset --soft)",
            "lab_dir": "lab-03b-git-rebase-stash",
            "start_cmd": "./setup.sh",
            "stop_cmd": "rm -rf workspace",
            "verify_type": "host",
            "verify_cmd": "./verify.sh",
            "targets": ["host (workspace/repo)"],
            "theory_html": """
<h3>Rebase, Cherry-pick, Stash и Squash</h3>
<ul>
  <li><strong><code>git rebase main</code>:</strong> перекладывает ветку поверх <code>main</code>. При конфликте: исправьте файл -> <code>git add</code> -> <code>git rebase --continue</code>.</li>
  <li><strong><code>git cherry-pick &lt;hash&gt;</code>:</strong> переносит один конкретный коммит из другой ветки.</li>
  <li><strong><code>git stash</code> / <code>git stash pop</code>:</strong> временно прячет незакоммиченные правки.</li>
  <li><strong><code>git reset --soft HEAD~3</code>:</strong> объединяет серию черновиков в один чистый коммит.</li>
</ul>
""",
            "quiz": [
                {
                    "id": "q1",
                    "question": "Что нужно выполнить после разрешения конфликта и git add во время git rebase main?",
                    "options": ["git rebase --continue", "git merge --continue", "git push --force"],
                    "answer": 0,
                    "explanation": "После разрешения конфликта на шаге rebase используется git rebase --continue."
                }
            ]
        },
        {
            "slug": "git-bisect-gitignore-tags",
            "title": "3.3 Git bisect, очистка .env, теги и detached HEAD",
            "lab_dir": "lab-03c-git-bisect-tags",
            "start_cmd": "./setup.sh",
            "stop_cmd": "rm -rf workspace",
            "verify_type": "host",
            "verify_cmd": "./verify.sh",
            "targets": ["host (workspace/repo)"],
            "theory_html": """
<h3><code>git bisect</code>, <code>git rm --cached</code> и теги</h3>
<ul>
  <li><strong><code>git bisect</code>:</strong> бинарный поиск коммита, сломавшего код (<code>git bisect start HEAD &lt;good&gt;</code> + <code>git bisect run ./test_calc.sh</code>, затем <code>git bisect reset</code>).</li>
  <li><strong><code>git rm --cached .env</code>:</strong> удаляет случайно закоммиченный файл из Git, оставляя его на диске.</li>
  <li><strong><code>git tag -a v1.2.0 -m "..."</code>:</strong> создаёт аннотированный релизный тег.</li>
  <li><strong><code>detached HEAD</code>:</strong> коммит без ветки можно спасти через <code>git reflog</code> и <code>git branch feature/recovery &lt;hash&gt;</code>.</li>
</ul>
""",
            "quiz": [
                {
                    "id": "q1",
                    "question": "Как удалить случайно закоммиченный файл .env из репозитория, но НЕ удалять его с вашего диска?",
                    "options": ["rm .env && git add .", "git rm --cached .env", "git clean -fd"],
                    "answer": 1,
                    "explanation": "Флаг --cached убирает файл только из индекса Git, оставляя его в рабочей директории."
                }
            ]
        }
    ]
}

