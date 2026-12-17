# Конфликт слияния

Конфликт возник при слиянии `feature/conflict-test` в `develop`: обе ветки меняли `README.md` в одной строке.

## Как разрешён

1. Выполнен `git merge develop` в ветке `feature/conflict-test`
2. В `README.md` удалены маркеры конфликта `<<<<<<<`, `=======`, `>>>>>>>`
3. Оставлены обе строки
4. `git add README.md`
5. `git commit -m "merge: разрешён конфликт README"`

## Команды
