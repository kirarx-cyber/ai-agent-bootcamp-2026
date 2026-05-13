"""
Interactive calibration: hover mouse over each VS Code element, press Enter to record.
Writes real coordinates into scenario.json.

Usage:
    python calibrate_interactive.py vscode_overview/scenario.json
"""

import json
import sys
import pyautogui

ELEMENTS = [
    ("explorer_icon",          "иконка Explorer (файлы) в Activity Bar"),
    ("search_icon",            "иконка Search (лупа) в Activity Bar"),
    ("source_control_icon",    "иконка Source Control (ветка) в Activity Bar"),
    ("extensions_icon",        "иконка Extensions (квадраты) в Activity Bar"),
    ("first_folder",           "первая папка в дереве файлов"),
    ("first_file",             "первый файл в дереве файлов"),
    ("new_file_icon",          "иконка New File (+ рядом с названием папки)"),
    ("search_input",           "поле ввода в Search панели"),
    ("replace_toggle",         "стрелка раскрыть замену в Search"),
    ("changed_files_list",     "список изменённых файлов в Source Control"),
    ("stage_button",           "кнопка + (stage) рядом с файлом в Source Control"),
    ("commit_message_input",   "поле ввода commit message"),
    ("extensions_search",      "поле поиска в Extensions"),
    ("editor_tab",             "таб открытого файла в редакторе"),
    ("terminal_panel",         "область ввода в терминале"),
    ("new_terminal_button",    "кнопка + (новый терминал) в панели терминала"),
    ("status_bar",             "нижняя строка статуса (синяя полоска)"),
]

def calibrate(scenario_path: str):
    with open(scenario_path, encoding="utf-8") as f:
        scenario = json.load(f)

    coords = {}
    print("=" * 55)
    print("Наводи мышь на элемент → нажми Enter для записи координаты")
    print("Нажми S → пропустить элемент")
    print("=" * 55)

    for key, label in ELEMENTS:
        while True:
            x, y = pyautogui.position()
            print(f"\n  [{key}]\n  {label}\n  Сейчас: x={x}, y={y}\n  Enter=записать  S=пропустить > ", end="", flush=True)
            ans = input().strip().lower()
            if ans == "s":
                print(f"  Пропущено.")
                break
            x, y = pyautogui.position()
            coords[key] = {"x": x, "y": y}
            print(f"  Записано: x={x}, y={y}")
            break

    # Apply to scenario
    updated = 0
    for step in scenario["steps"]:
        for action in step["cursor_actions"]:
            target = action.get("target")
            if target and target in coords:
                action["x_approx"] = coords[target]["x"]
                action["y_approx"] = coords[target]["y"]
                updated += 1

    # Also fix center_screen and generic positions
    if coords.get("editor_tab"):
        for step in scenario["steps"]:
            for action in step["cursor_actions"]:
                if action.get("target") == "center_screen":
                    action["x_approx"] = coords["editor_tab"]["x"]
                    action["y_approx"] = coords["editor_tab"]["y"] + 200

    with open(scenario_path, "w", encoding="utf-8") as f:
        json.dump(scenario, f, ensure_ascii=False, indent=2)

    print(f"\nГотово — обновлено {updated} действий в {scenario_path}")


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "vscode_overview/scenario.json"
    calibrate(path)
