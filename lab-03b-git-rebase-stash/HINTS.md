# Подсказки для Lab 03b

<details>
<summary>Задача 1: rebase с конфликтом</summary>

```bash
git checkout feature/cache
git rebase main
# В cache.conf оставляем:
# CACHE_TTL=120
# MAX_CONN=100
git add cache.conf
git rebase --continue
```

</details>

<details>
<summary>Задача 2: cherry-pick</summary>

```bash
git checkout main
git log --oneline hotfix/auth -n 3
git cherry-pick <HASH_КОММИТА_fix_null_pointer>
```

</details>

<details>
<summary>Задача 3: git stash</summary>

```bash
git checkout feature/ui
git stash list
git stash pop
git add ui.conf
git commit -m "feat: enable dark theme"
```

</details>

<details>
<summary>Задача 4: git reset --soft</summary>

```bash
git checkout feature/cleanup
git log --oneline -n 4
git reset --soft HEAD~3
git commit -m "feat: add parser"
```

</details>
