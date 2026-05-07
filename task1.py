import argparse
import shutil
from pathlib import Path


def copy_files(source_dir: Path, destination_dir: Path):
    """
    Рекурсивно копіює файли із source_dir
    у destination_dir та сортує їх за розширенням.
    """

    try:
        for item in source_dir.iterdir():
            # Якщо це директорія — рекурсивний виклик
            if item.is_dir():
                copy_files(item, destination_dir)

            # Якщо це файл — копіюємо
            elif item.is_file():
                # Отримуємо розширення файлу
                extension = item.suffix[1:].lower()

                # Якщо файл без розширення
                if not extension:
                    extension = "no_extension"

                # Створюємо папку за розширенням
                target_folder = destination_dir / extension
                target_folder.mkdir(parents=True, exist_ok=True)

                # Шлях до нового файлу
                target_file = target_folder / item.name

                # Копіювання файлу
                shutil.copy2(item, target_file)

                print(f"Скопійовано: {item} -> {target_file}")

    except PermissionError:
        print(f"Немає доступу до: {source_dir}")

    except Exception as error:
        print(f"Помилка при обробці {source_dir}: {error}")


def main():

    # Парсинг аргументів командного рядка
    parser = argparse.ArgumentParser(
        description="Рекурсивне копіювання та сортування файлів"
    )

    parser.add_argument("source", help="Шлях до вихідної директорії")

    parser.add_argument(
        "destination",
        nargs="?",
        default="dist",
        help="Шлях до директорії призначення (за замовчуванням: dist)",
    )

    args = parser.parse_args()

    source_path = Path(args.source)
    destination_path = Path(args.destination)

    # Перевірка існування вихідної директорії
    if not source_path.exists():
        print("Вихідна директорія не існує!")
        return

    if not source_path.is_dir():
        print("Вказаний шлях не є директорією!")
        return

    # Створення директорії призначення
    destination_path.mkdir(parents=True, exist_ok=True)

    # Запуск рекурсивного копіювання
    copy_files(source_path, destination_path)

    print("\nКопіювання завершено!")


if __name__ == "__main__":
    main()
