# Подсказки для Lab 03

<details>
<summary>Задача 1: merge-конфликт</summary>

```bash
git checkout main
git merge feature/ports
# Отредактируй app.conf, чтобы внутри осталось:
# PORT=8080
# TIMEOUT=30
git add app.conf
git commit --no-edit
```

</details>

<details>
<summary>Задача 2: git commit --amend</summary>

```bash
git checkout feature/readme
git add ENV.md
git commit --amend -m "docs: add README and ENV"
```

</details>

<details>
<summary>Задача 3: git revert</summary>

```bash
git checkout main
git log --oneline
# Найди хэш коммита "bad: break database url"
git revert <HASH> --no-edit
git push origin main
```

</details>

<details>
<summary>Задача 4: git reflog</summary>

```bash
git checkout feature/metrics
git reflog
# Найди строчку с "commit: feat: add prometheus endpoint" и её хэш
git reset --hard <HASH>
```

</details>
