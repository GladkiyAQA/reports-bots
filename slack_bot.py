import datetime
import requests

# Конфигурация
SLACK_WEBHOOK_URL = ... # Webhook Slack для отправки сообщений
GITLAB_PAGES_URL = ... # Базовый URL для ссылки на GitLab Jobs


def pytest_terminal_summary(terminalreporter):
    """
    Отправляем отчет в Slack после завершения тестов.
    """
    # Сбор статистики
    passed = len(terminalreporter.stats.get('passed', []))
    failed = len(terminalreporter.stats.get('failed', []))
    skipped = len(terminalreporter.stats.get('skipped', []))
    errors = len(terminalreporter.stats.get('error', []))

    # Формирование простого текстового сообщения
    message = (
        f"*РЕЗУЛЬТАТЫ ТЕСТОВ*\n"
        f":calendar: *Время запуска:* {datetime.datetime.now()}\n"
        f":white_check_mark: *Пройдено:* {passed}\n"
        f":x: *Не пройдено:* {failed}\n"
        f":arrow_forward: *Пропущено:* {skipped}\n"
        f":warning: *Ошибки:* {errors}\n"
        f"\n"
        f"<{GITLAB_PAGES_URL}|Подробнее на GitLab Pages>"
    )

    # Отправка сообщения в Slack
    try:
        response = requests.post(
            url=SLACK_WEBHOOK_URL,
            headers={"Content-Type": "application/json"},
            json={"text": message}  # Упрощенная структура сообщения
        )
        response.raise_for_status()
    except Exception as e:
        print(f"Failed to send Slack report: {str(e)}")