# QUALITY_GATE.md — чеклист перед завершением задачи

Перед финальным ответом Codex обязан пройти этот чеклист.

## 1. Scope

- [ ] Задача понята.
- [ ] Нетривиальные assumptions записаны.
- [ ] Если нужны были вопросы — они заданы.
- [ ] Сделано ровно то, что просили, без лишнего расширения scope.

## 2. GitHub / docs

- [ ] GitHub проверен, если задача нетривиальная.
- [ ] Найдены и сравнены похожие решения.
- [ ] Официальная документация проверена для критичных API/SDK.
- [ ] Лицензии учтены, если использовались идеи из OSS.

## 3. Code quality

- [ ] Код минимален и понятен.
- [ ] Нет hardcoded secrets.
- [ ] Нет мёртвого кода.
- [ ] Ошибки обрабатываются.
- [ ] Типы корректны.
- [ ] Публичные API не сломаны без причины.
- [ ] Документация обновлена, если поведение изменилось.

## 4. Tests

- [ ] Unit tests добавлены/обновлены, если применимо.
- [ ] Integration tests добавлены/обновлены, если применимо.
- [ ] Regression test добавлен для багфикса, если возможно.
- [ ] Ручной тестовый сценарий описан.

## 5. Commands

Выполни доступные команды:

```bash
npm run lint
npm run typecheck
npm test
npm run build
```

Если проект не Node.js, выбери аналоги.

## 6. Security

- [ ] Проверены auth boundaries.
- [ ] Проверены permissions/RLS.
- [ ] Проверен ввод пользователя.
- [ ] Нет утечки PII/secrets.
- [ ] Нет опасных SQL/command injections.
- [ ] Нет destructive действий без подтверждения.

## 7. Deploy readiness

- [ ] Env vars перечислены.
- [ ] Migration plan есть.
- [ ] Rollback plan есть для рискованных изменений.
- [ ] Логи/мониторинг понятны.
- [ ] Production impact описан.

## 8. Final report

Финальный ответ должен содержать:

```md
## Result

Сделано:
- 

Проверено:
- 

Команды:
- 

Изменённые файлы:
- 

GitHub/Docs:
- 

Риски:
- 

Как запустить:
- 

Следующие шаги:
- 
```
# EKT publication gate

If the contribution policy requires human understanding, run the bound
`engineering_knowledge.py gate` check immediately before the approved
publication operation. FAIL, BLOCKED, missing policy evidence or a changed
patch stops the supported workflow. The local check is not server enforcement
and cannot authorize commands on its own. See `docs/engineering-knowledge.md`.
