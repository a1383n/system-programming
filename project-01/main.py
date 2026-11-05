import os
import winreg
from datetime import datetime

settings = {
    "Username": "Student",
    "Language": "English",
    "SavePath": os.path.expanduser(r'~\Documents'),
    "LastRun": "First run"
}

key = None

try:
    key = winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Software\StudentApp")

    for name, default in settings.items():
        try:
            value, data_type = winreg.QueryValueEx(key, name)
            if data_type == winreg.REG_SZ:
                settings[name] = value
            else:
                print(name + ": Invalid type. Using default.")
        except FileNotFoundError:
            pass

        print(name + ":", settings[name])

    for name, value in settings.items():
        if name != "LastRun":
            new_value = input("Enter new " + name + " (Enter to keep current): ")

            if new_value:
                settings[name] = new_value

    settings["LastRun"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    for name, value in settings.items():
        winreg.SetValueEx(key, name, 0, winreg.REG_SZ, value)

    print("Settings saved.")

except OSError as error:
    print("Registry error:", error)

finally:
    if key is not None:
        key.Close()
