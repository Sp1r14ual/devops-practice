# Lab 03b: Git — `rebase`, `cherry-pick`, `stash` и `reset --soft`

Вторая лаба по Git для отработки повседневных операций с историей веток. Работает локально на хосте без контейнеров.

## Быстрый старт

```bash
cd /home/sp1r14ual/devops-practice/lab-03b-git-rebase-stash
chmod +x setup.sh verify.sh
./setup.sh
cd workspace/repo
```

Проверка прогресса (из `lab-03b-git-rebase-stash`):
```bash
./verify.sh
```

---

## Задания

### Задача 1. Перебазирование (`git rebase`) с конфликтом
В ветке `feature/cache` изменили `CACHE_TTL=120`, а в `main` за это время подняли `MAX_CONN=100` (и `CACHE_TTL=60`).
1. Переключись на `feature/cache`.
2. Выполни `git rebase main` (вместо `merge`, чтобы история осталась линейной!).
3. Разреши конфликт в `cache.conf`, оставив `CACHE_TTL=120` и `MAX_CONN=100`.
4. Продолжи rebase (`git add cache.conf && git rebase --continue`).

---

### Задача 2. Точечный перенос коммита (`git cherry-pick`)
В ветке `hotfix/auth` два коммита:
- `"wip: experimental oauth refactor"` (добавляет `oauth_wip.txt` — **его брать нельзя!**)
- `"fix: null pointer in token check"` (чинит `auth.conf`)

1. Переключись на `main`.
2. Посмотри коммиты ветки `hotfix/auth` (`git log --oneline hotfix/auth`).
3. Перенеси в `main` **только** коммит `"fix: null pointer in token check"` с помощью `git cherry-pick <hash>`.

---

### Задача 3. Работа с `git stash`
В репозитории заранее спрятаны незакоммиченные изменения (`git stash list` покажет `"wip: dark theme"`).
1. Переключись на ветку `feature/ui`.
2. Извлеки отложенные изменения (`git stash pop`).
3. Закоммить `ui.conf` в ветку `feature/ui`.

---

### Задача 4. Объединение черновых коммитов (`git reset --soft`)
В ветке `feature/cleanup` сейчас 3 коммита (`"feat: add parser"`, `"wip 1"`, `"wip 2"`).
1. Переключись на `feature/cleanup`.
2. Объедини все 3 коммита в **один** чистый коммит, сохранив итоговое содержимое `parser.py` (подсказка: `git reset --soft HEAD~3` и затем `git commit -m "feat: add parser"`).
