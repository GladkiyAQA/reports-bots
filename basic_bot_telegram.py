import requests
import datetime

CHAT_ID = ... # Идентификатор чата в Telegram, куда отправлять результаты
TOKEN  = ... # Токен бота Telegram для отправки сообщений
GITLAB_URL = ... # Базовый URL для ссылки на файлы репозитория на GitLab

def pytest_terminal_summary(terminalreporter, exitstatus):
    # Если это один из воркеров xdist — ничего не делаем
    config = terminalreporter.config
    if hasattr(config, "workerinput"):
        return

    # Считаем результаты только в master-процессе
    passed  = len(terminalreporter.stats.get("passed",  []))
    failed  = len(terminalreporter.stats.get("failed",  []))
    skipped = len(terminalreporter.stats.get("skipped", []))
    errors  = len(terminalreporter.stats.get("errors",  []))

    message = (
        f"*РЕЗУЛЬТАТЫ ТЕСТОВ:*\n"
        f"Время запуска: {datetime.datetime.now()}\n\n"
        f"✅ *Пройдено:* {passed}\n"
        f"❌ *Не пройдено:* {failed}\n"
        f"⏭ *Пропущено:* {skipped}\n"
        f"⚠️ *Ошибки:* {errors}\n\n"
        f"[Подробнее на GitLab Pages]({GITLAB_URL})"
    )

    try:
        response = requests.post(
            f"https://api.telegram.org/bot{TOKEN}/sendMessage",
            json={
                "chat_id": CHAT_ID,
                "text": message,
                "parse_mode": "Markdown",
                "disable_web_page_preview": True
            }
        )
        response.raise_for_status()
    except Exception as e:
        print(f"Ошибка при отправке сообщения в Telegram: {e}")