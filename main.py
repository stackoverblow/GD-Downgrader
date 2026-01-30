import subprocess
import os
import shutil
from getpass import getpass

# Path to SteamCMD executable
STEAMCMD = os.path.join(os.getcwd(), r"Steam\steamcmd.exe")

print("Enter your Steam credentials to verify ownership of Geometry Dash.\n")
username = input("Steam Username: ")
password = getpass("Steam Password: ")

# Command to download the depot
command = [
    STEAMCMD,
    "+login", username, password,
    "+download_depot", "322170", "322171", "7678373534998244044",
    "+quit"
]

# Run SteamCMD and wait until it's done
subprocess.run(command, check=True)

# Paths for downloaded content and target installation
DOWNLOAD = os.path.join(os.getcwd(), r"Steam\steamapps\content\app_322170\depot_322171")
INPUT = r"C:\Program Files (x86)\Steam\steamapps\common\Geometry Dash"

# Remove old installation if it exists
if os.path.exists(INPUT):
    shutil.rmtree(INPUT)

# Recreate the target folder
os.makedirs(INPUT, exist_ok=True)

# Move all contents from DOWNLOAD to INPUT
for item in os.listdir(DOWNLOAD):
    src = os.path.join(DOWNLOAD, item)
    dst = os.path.join(INPUT, item)
    shutil.move(src, dst)

print(f"Downloaded 2.207 to \"{DOWNLOAD}\"")
print("Successfully installed 2.207 to Steam!")