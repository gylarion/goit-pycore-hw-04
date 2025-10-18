import sys
from pathlib import Path
from colorama import init, Fore, Style

def print_dir_structure(path: Path, prefix: str = ""):
    try:
        items = sorted(path.iterdir(), key=lambda x: (not x.is_dir(), x.name.lower()))
    except PermissionError:
        print(Fore.RED + prefix + "[Permission Denied]" + Style.RESET_ALL)
        return

    for index, item in enumerate(items):
        connector = "┣ " if index < len(items) - 1 else "┗ "

        if item.is_dir():
            print(prefix + Fore.BLUE + connector + item.name + Style.RESET_ALL)
            print_dir_structure(item, prefix + ("┃ " if index < len(items) - 1 else "  "))
        else:
            print(prefix + Fore.GREEN + connector + item.name + Style.RESET_ALL)

def main():
    init(autoreset=True)  # Ініціалізація colorama

    if len(sys.argv) < 2:
        print("❌ Помилка: Не вказано шлях до директорії.\nПриклад: python hw03.py /шлях/до/папки")
        return

    dir_path = Path(sys.argv[1])

    if not dir_path.exists():
        print(f"❌ Помилка: Шлях '{dir_path}' не існує.")
        return

    if not dir_path.is_dir():
        print(f"❌ Помилка: Шлях '{dir_path}' не є директорією.")
        return

    print(Fore.CYAN + f"📦 {dir_path.name}" + Style.RESET_ALL)
    print_dir_structure(dir_path)

if __name__ == "__main__":
    main()
