import requests  # библиотека для HTTP-запросов
import datetime  # модуль для работы с датой и временем

# Токен бота Telegram для отправки сообщений
TOKEN = ...
# Идентификатор чата в Telegram, куда отправлять результаты
CHAT_ID = ...
# Базовый URL для ссылки на файлы репозитория на GitLab
GITLAB_PAGE_URL = ...


def pytest_terminal_summary(terminalreporter):
    """
    Хук pytest, выполняющийся после завершения всех тестов.
    Собирает статистику по результатам и отправляет сводку в Telegram.
    """

    config = terminalreporter.config
    if hasattr(config, "workerinput"):
        return

    # Фиксируем время запуска сборки (под конец, хотя обычно это начало)
    start_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Структура для хранения агрегированных результатов по каждому файлу тестов
    suite_results = {
        # заранее задаём для одного набора, можно расширять динамически
        "test_users.py": {"passed": 0, "failed": 0, "skipped": 0, "errors": 0},
    }

    # Проходим по всем результатам, которые pytest сохранил в terminalreporter.stats
    for outcome, reports in terminalreporter.stats.items():
        for report in reports:
            # report.nodeid выглядит как: test_users.py::TestUser::test_create_user
            suite_name = report.nodeid.split("::")[0]  # вытаскиваем только имя файла тестов

            # Если встретился новый файл тестов, инициализируем для него счётчики
            if suite_name not in suite_results:
                suite_results[suite_name] = {
                    "passed": 0,
                    "failed": 0,
                    "skipped": 0,
                    "errors": 0,
                }

            # Увеличиваем соответствующий счётчик
            if outcome == "passed":
                suite_results[suite_name]["passed"] += 1
            elif outcome == "failed":
                suite_results[suite_name]["failed"] += 1
            elif outcome == "skipped":
                suite_results[suite_name]["skipped"] += 1
            elif outcome == "error":
                suite_results[suite_name]["errors"] += 1

    # Формируем текст сообщения для Telegram
    message = (
        f"*РЕЗУЛЬТАТЫ ТЕСТОВ:*\n\n"
        f"🕒 *Время запуска:* {start_time}\n\n"
    )

    for suite, results in suite_results.items():
        message += (
            f"📂 *Набор тестов:* `{suite}`\n"
            f"✅ *Пройдено:* {results['passed']}\n"
            f"❌ *Не пройдено:* {results['failed']}\n"
            f"⏭ *Пропущено:* {results['skipped']}\n"
            f"⚠️ *Ошибки:* {results['errors']}\n"
            f"-----------------------------\n\n"
        )

    # Добавляем ссылку на GitLab
    message += f"[Подробнее на GitLab Pages]({GITLAB_PAGE_URL})"

    try:
        # Отправляем POST-запрос к Telegram Bot API
        response = requests.post(
            url=f"https://api.telegram.org/bot{TOKEN}/sendMessage",
            headers={"Content-Type": "application/json"},
            json={
                "chat_id": CHAT_ID,
                "text": message,
                "parse_mode": "Markdown",
                "disable_web_page_preview": True,
            },
        )
        # Проверяем, нет ли ошибок в ответе
        response.raise_for_status()
    except requests.RequestException as e:
        # Если запрос не удался, выводим содержимое ответа для отладки
        if e.response is not None:
            print("Ответ Телеграмма:", e.response.json())
