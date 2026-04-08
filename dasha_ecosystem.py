from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from typing import Dict, List


@dataclass(frozen=True)
class Document:
    title: str
    description: str
    link: str


class DashaBot:
    """Демонстрационный бот-помощник для посетителей."""

    def __init__(self) -> None:
        self.documents: List[Document] = [
            Document(
                title="Заявление на зачисление",
                description="Форма заявления для новых учащихся.",
                link="/docs/enrollment_application.pdf",
            ),
            Document(
                title="Справка об обучении",
                description="Запрос официальной справки об обучении.",
                link="/docs/study_certificate_request.pdf",
            ),
            Document(
                title="Согласие на обработку персональных данных",
                description="Документ для оформления согласия родителей/ученика.",
                link="/docs/personal_data_consent.pdf",
            ),
        ]

        self.report_templates: Dict[str, str] = {
            "посещаемость": "Отчет по посещаемости",
            "успеваемость": "Отчет по успеваемости",
            "мероприятие": "Отчет о проведенном мероприятии",
        }

        self.schedule: Dict[str, List[str]] = {
            "понедельник": [
                "09:00 — Математика (каб. 12)",
                "10:00 — Русский язык (каб. 7)",
                "11:00 — Информатика (каб. 21)",
            ],
            "вторник": [
                "09:00 — Физика (каб. 15)",
                "10:00 — История (каб. 11)",
                "11:00 — Английский язык (каб. 9)",
            ],
            "среда": [
                "09:00 — Биология (каб. 14)",
                "10:00 — Химия (каб. 16)",
                "11:00 — Литература (каб. 8)",
            ],
            "четверг": [
                "09:00 — География (каб. 10)",
                "10:00 — Обществознание (каб. 13)",
                "11:00 — Алгебра (каб. 12)",
            ],
            "пятница": [
                "09:00 — Геометрия (каб. 12)",
                "10:00 — Физкультура (спортзал)",
                "11:00 — Классный час (каб. 5)",
            ],
        }

    def find_documents(self, query: str) -> List[Document]:
        query_lower = query.lower().strip()
        if not query_lower:
            return []
        return [
            doc
            for doc in self.documents
            if query_lower in doc.title.lower() or query_lower in doc.description.lower()
        ]

    def build_report(self, report_type: str, author: str = "Сотрудник") -> str:
        report_key = report_type.lower().strip()
        if report_key not in self.report_templates:
            available = ", ".join(sorted(self.report_templates))
            return f"Неизвестный тип отчета. Доступно: {available}."

        report_name = self.report_templates[report_key]
        return (
            f"{report_name}\n"
            f"Дата: {date.today().isoformat()}\n"
            f"Ответственный: {author}\n"
            "Краткие итоги:\n"
            "- ...\n"
            "- ...\n"
            "Рекомендации:\n"
            "- ..."
        )

    def get_schedule(self, day: str) -> List[str]:
        return self.schedule.get(day.lower().strip(), [])


def print_help() -> None:
    print(
        "Доступные команды:\n"
        "  help                         — показать подсказку\n"
        "  find <запрос>                — найти документы\n"
        "  report <тип>                 — составить черновик отчета\n"
        "  schedule <день>              — показать расписание\n"
        "  exit                         — выйти"
    )


def main() -> None:
    bot = DashaBot()
    print("Добро пожаловать! Я Даша, ваш помощник.")
    print_help()

    while True:
        raw = input("\n> ").strip()
        if not raw:
            continue

        if raw == "exit":
            print("До свидания!")
            break

        if raw == "help":
            print_help()
            continue

        command, *args = raw.split(maxsplit=1)
        value = args[0] if args else ""

        if command == "find":
            docs = bot.find_documents(value)
            if not docs:
                print("Ничего не найдено.")
                continue
            for idx, doc in enumerate(docs, start=1):
                print(f"{idx}. {doc.title} — {doc.description} ({doc.link})")
            continue

        if command == "report":
            print(bot.build_report(value or "посещаемость"))
            continue

        if command == "schedule":
            items = bot.get_schedule(value)
            if not items:
                print("На этот день расписание не найдено.")
                continue
            print(f"Расписание на {value}:")
            for lesson in items:
                print(f"- {lesson}")
            continue

        print("Неизвестная команда. Введите 'help'.")


if __name__ == "__main__":
    main()
