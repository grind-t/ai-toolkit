from __future__ import annotations

import json
import re
import sys


ANSWER_HEADING = "## Ответ по существу"
NUANCES_HEADING = "## Нюансы"
NO_NUANCES = "Нет."
SEVERITIES = ("blocker", "critical", "major", "minor", "trivial")
NUANCE_ITEM = re.compile(r"- (blocker|critical|major|minor|trivial): (\S.*)")

FORMAT_REASON = (
    "Всегда оформляй финальный ответ в двух секциях в указанном порядке. "
    "Под заголовком «## Ответ по существу» дай минимальный прямой ответ "
    "на исходный последний запрос пользователя. "
    "Под заголовком «## Нюансы» перечисли только существенные для ответа нюансы. "
    "Каждый пункт оформи отдельной строкой «- severity: текст». "
    "Упорядочь пункты от более серьёзных к менее серьёзным: "
    "blocker, critical, major, minor, trivial. "
    "Если нюансов нет, напиши «Нет.»."
)


def revision_reason(answer: str) -> str | None:
    heading, _, body = answer.replace("\r\n", "\n").strip().partition("\n")
    if heading.rstrip() != ANSWER_HEADING:
        return FORMAT_REASON

    sections = re.split(r"(?m)^" + re.escape(NUANCES_HEADING) + r"[ \t]*$", body)
    if len(sections) != 2 or not sections[0].strip():
        return FORMAT_REASON

    nuances = sections[1].strip()
    if nuances == NO_NUANCES:
        return None

    ranks = []
    for line in nuances.splitlines():
        if not line.strip():
            continue
        match = NUANCE_ITEM.fullmatch(line.rstrip())
        if match is None:
            return FORMAT_REASON
        ranks.append(SEVERITIES.index(match[1]))

    if not ranks or ranks != sorted(ranks):
        return FORMAT_REASON
    return None


def main() -> None:
    event = json.load(sys.stdin)
    answer = event.get("last_assistant_message")
    if event.get("stop_hook_active") or not answer:
        return

    reason = revision_reason(answer)
    if reason:
        print(json.dumps({"decision": "block", "reason": reason}, ensure_ascii=False))


if __name__ == "__main__":
    main()
