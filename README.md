# ai-toolkit

Набор навыков (Agent Skills), который устанавливается как плагин в **Claude Code** и **Codex**.
Один и тот же каталог `skills/` используется обоими агентами.

## Структура

```
ai-toolkit/
├── .claude-plugin/
│   ├── plugin.json        # манифест плагина Claude Code
│   └── marketplace.json   # маркетплейс Claude Code
├── .codex-plugin/
│   └── plugin.json        # манифест плагина Codex
├── .agents/plugins/
│   └── marketplace.json   # маркетплейс Codex
├── hooks/
│   ├── hooks.json        # Stop-хук формата финального ответа
│   └── check_final_answer.py
└── skills/
    └── <skill-name>/
        └── SKILL.md
```

## Установка

### Claude Code

```
/plugin marketplace add grind-t/ai-toolkit
/plugin install toolkit@toolkit
```

Локально: `/plugin marketplace add ./ai-toolkit`.

### Codex

```bash
codex plugin marketplace add grind-t/ai-toolkit
```

Затем установите `toolkit` из каталога плагинов (`/plugins` в Codex).
Локально: `codex plugin marketplace add ./ai-toolkit`.

Все навыки запускаются вручную. В Claude Code используйте `/toolkit:<skill-name>`, в Codex выберите навык через `$`.

## Формат финального ответа

Stop-хук автоматически проверяет две секции: `## Ответ по существу` и `## Нюансы`.
Нюансы перечисляются строками `- severity: текст` в порядке `blocker`, `critical`, `major`, `minor`, `trivial`.
Если нюансов нет, секция содержит `Нет.`. При нарушении формата хук просит переписать ответ.
Для запуска требуется `python3`. Claude Code подхватывает `hooks/hooks.json` автоматически, в Codex путь указан в манифесте плагина.

## Добавление навыка

1. Создайте `skills/<skill-name>/SKILL.md`.
2. Во frontmatter укажите `name` (kebab-case, совпадает с именем папки) и `description` — что делает навык и когда его применять.
3. Для ручного запуска добавьте во frontmatter `disable-model-invocation: true` (Claude Code) и создайте `skills/<skill-name>/agents/openai.yaml` с `policy.allow_implicit_invocation: false` (Codex).
4. Поднимите `version` в обоих `plugin.json`.

```markdown
---
name: my-skill
description: Что делает навык и когда его использовать.
disable-model-invocation: true
---

...
```

## Навыки

| Навык | Описание |
|---|---|
| `step-by-step` | Пошаговая работа: один шаг → обсуждение → выполнение после явного «ок» → следующий шаг |
| `context-principles` | Принципы вместо запретов (pit of success) и минимально достаточные артефакты |
| `communication-principles` | Принципы общения: конструктивное несогласие, сообщение о сбоях и объяснение от общего к деталям |
| `reference` | Объясняет, что такое reference в инструкциях для LLM |
