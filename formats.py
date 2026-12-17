presets = {
    "1": ("Practice", 30, 20, 10, True),
    "2": ("Sprint", 10, 10, 5, False),
    "3": ("Standard", 60, 60, 10, False),
}


def number(label, default):
    while True:
        value = input(f"{label} [{default}]: ").strip()
        if not value:
            return default
        if value.isdecimal() and len(value) <= 5 and int(value) > 0:
            return int(value)
        print("Enter a whole number from 1 to 99999.")


def choose():
    for key, (name, minutes, count, limit, pause) in presets.items():
        rule = "pause allowed" if pause else "no pause"
        print(f"{key}. {name} | {minutes} min | {count} bullets | 0-{limit} | {rule}")
    print("4. Custom")
    while True:
        key = input("Choose a format: ").strip()
        if key in presets:
            name, minutes, count, limit, pause = presets[key]
            break
        if key == "4":
            name, minutes, count = "Custom", 30, 20
            limit = number("Maximum score per bullet", 10)
            pause = input("Allow pauses? [y/N]: ").strip().lower() in ("y", "yes")
            break
        print("Choose 1, 2, 3 or 4.")

    return {
        "name": name,
        "duration": number("Enter time in minutes", minutes) * 60,
        "count": number("Total bullets", count),
        "limit": limit,
        "pause": pause,
    }
