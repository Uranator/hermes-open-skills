# Contributing to hermes-open-skills

Спасибо за интерес к проекту! Мы приветствуем ваш вклад.

## Стандарты коммитов

### Conventional Commits

Все коммиты должны следовать спецификации [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>[optional scope]: <description>

[optional body]

[optional footer(s)]
```

**Типы (type):**
- `feat` — новая функциональность
- `fix` — исправление бага
- `docs` — изменения в документации
- `style` — форматирование, пробелы, точка с запятой и т.д.
- `refactor` — рефакторинг кода без изменения поведения
- `perf` — улучшение производительности
- `test` — добавление или исправление тестов
- `chore` — обслуживание, обновление зависимостей, CI
- `build` — изменения в системе сборки
- `ci` — изменения в CI конфигурации

**Примеры:**
```
feat(router): add WireGuard mesh support
fix(singbox): resolve Reality handshake timeout
docs: update README with new skills table
chore(deps): update sing-box to 1.12.0
```

### DCO Sign-off

Все коммиты должны быть подписаны (DCO — Developer Certificate of Origin):

```bash
git commit -s -m "feat: add new skill"
```

Это добавляет в коммит строку:
```
Signed-off-by: Your Name <email@example.com>
```

Подписание подтверждает, что вы имеете право вносить изменения и соглашаетесь с условиями лицензии.

## Pull Request Process

### PR Template

При создании PR заполните следующий шаблон:

```markdown
## Описание
Краткое описание изменений.

## Тип изменений
- [ ] Bug fix (non-breaking change which fixes an issue)
- [ ] New feature (non-breaking change which adds functionality)
- [ ] Breaking change (fix or feature that would cause existing functionality to not work as expected)
- [ ] Documentation update
- [ ] Refactoring / Code quality

## Связанные Issues
Closes #(issue number)

## Checklist
- [ ] Мой код следует стилю проекта
- [ ] Я добавил тесты для своих изменений (если применимо)
- [ ] Все тесты проходят локально
- [ ] Я обновил документацию (если применимо)
- [ ] Мои коммиты следуют Conventional Commits
- [ ] Мои коммиты подписаны (DCO sign-off)
- [ ] Я проверил, что нет приватных данных в изменениях

## Скриншоты / Логи (если применимо)
```

### Процесс ревью

1. Создайте форк репозитория
2. Создайте feature-ветку от `main`: `git checkout -b feat/your-feature`
3. Внесите изменения с подписанными коммитами (`git commit -s`)
4. Запушьте ветку: `git push origin feat/your-feature`
5. Создайте Pull Request в `main`
6. Дождитесь code review и CI проверок
7. После одобрения — squash & merge

## Правила

1. **Никаких приватных данных** — токены, пароли, ключи, IP адреса, личные конфиги
2. **Main ветка защищена** — прямые пуши запрещены, только через PR
3. **CI должен быть зелёным** — все проверки должны проходить
4. **Минимум один approver** — требуется код-ревью
5. **Squash при merge** — история коммитов очищается

## Запуск проверок локально

```bash
# Проверка формата коммитов (если установлен commitlint)
npx commitlint --from=main

# Проверка линтера (если есть)
npm run lint
```

## Сообщить о проблеме

Используйте [GitHub Issues](https://github.com/uranator/hermes-open-skills/issues) с шаблонами:
- Bug Report
- Feature Request
- Documentation Improvement

## Кодекс поведения

Будьте уважительны и конструктивны. Проект следует [Contributor Covenant](https://www.contributor-covenant.org/).