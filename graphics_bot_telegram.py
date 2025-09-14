import requests
import matplotlib.pyplot as plt

CHAT_ID = ... # Идентификатор чата в Telegram, куда отправлять результаты
TOKEN  = ... # Токен бота Telegram для отправки сообщений
GITLAB_URL = ... # Базовый URL для ссылки на файлы репозитория на GitLab

def pytest_terminal_summary(terminalreporter):
    # Если это один из воркеров xdist — ничего не делаем
    config = terminalreporter.config
    if hasattr(config, "workerinput"):
        return

    # Собираем результаты тестов
    passed = len(terminalreporter.stats.get('passed', []))
    failed = len(terminalreporter.stats.get('failed', []))
    skipped = len(terminalreporter.stats.get('skipped', []))
    errors = len(terminalreporter.stats.get('error', []))

    # Формируем текстовое сообщение
    message = (
        f"*РЕЗУЛЬТАТЫ ТЕСТОВ:*\n\n"
        f"✅ Пройдено: {passed}\n"
        f"❌ Не пройдено: {failed}\n"
        f"⏭ Пропущено: {skipped}\n"
        f"⚠️ Ошибки: {errors}\n\n"
        f"[Подробнее на GitLab Pages]({GITLAB_PAGE_URL})"
    )

    try:
        # Создаём круговую диаграмму с количеством тестов
        labels = ['Пройдено', 'Не пройдено', 'Пропущено', 'Ошибки']
        values = [passed, failed, skipped, errors]
        colors = ['#4CAF50', '#F44336', '#FFC107', '#9C27B0']

        plt.figure(figsize=(6, 6))
        plt.pie(values, labels=[f"{l}: {v}" for l, v in zip(labels, values)],
                startangle=140, colors=colors)
        plt.title('Результаты тестов')
        plt.savefig('test_results_chart.png')
        plt.close()

        # Отправляем текстовое сообщение
        requests.post(
            f"https://api.telegram.org/bot{TOKEN}/sendMessage",
            json={
                "chat_id": CHAT_ID,
                "text": message,
                "parse_mode": "Markdown",
                "disable_web_page_preview": True
            }
        )

        # Отправляем круговую диаграмму
        with open('test_results_chart.png', 'rb') as chart:
            requests.post(
                f"https://api.telegram.org/bot{TOKEN}/sendPhoto",
                data={"chat_id": CHAT_ID},
                files={"photo": chart}
            )

    except Exception as e:
        print(f"Ошибка отправки отчёта: {e}")