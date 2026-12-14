# Подсказки для Lab 03c

<details>
<summary>Задача 1: git bisect run</summary>

```bash
git log --oneline
# Первый коммит ("init: working calc and test") — хороший
git bisect start HEAD <HASH_ПЕРВОГО_КОММИТА>
git bisect run ./test_calc.sh
# Скопируй найденный хэш (первый bad commit):
echo "<HASH>" > CULPRIT.txt
git bisect reset
```

</details>

<details>
<summary>Задача 2: git rm --cached .env</summary>

```bash
git rm --cached .env
echo ".env" >> .gitignore
git add .gitignore
git commit -m "chore: untrack .env and add to gitignore"
```

</details>

<details>
<summary>Задача 3: тег и push</summary>

```bash
git tag -a v1.2.0 -m "Release 1.2.0"
git push origin main
git push origin v1.2.0
```

</details>

<details>
<summary>Задача 4: спасение из detached HEAD</summary>

```bash
git reflog
# Найди строку "commit: feat: save important config" и его хэш:
git branch feature/recovery <HASH>
```

</details>
