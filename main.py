
import platform
import os
import json
import sys
import shutil
import locale
		
def main():

	info = {
		"os_name":     platform.system(),
		"os_release":  platform.release(),
		"os_version":  platform.version(),
		"machine":     platform.machine(),
		"architecture":platform.architecture()[0],
		"hostname":    platform.node(),
		"python":      platform.python_version(),
		"compiler":    platform.python_compiler(),
		"implementation": platform.python_implementation(),
		"cpu_count":   os.cpu_count(),
		"disk_total":  shutil.disk_usage("/").total,
		"disk_free":   shutil.disk_usage("/").free,
		"encoding":    sys.getdefaultencoding(),
		"locale":      locale.getlocale(),
	}

		
	with open("os_info.json", "w", encoding="utf-8") as lab:
		lab.write(json.dumps(info, indent=4))

	print(f"OS: {platform.system()}\nSaved to os_info.json")

if __name__ == "__main__":
	main()
