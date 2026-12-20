import os
import shutil
import stat
from pathlib import Path

from git import Repo
from SteamPathFinder import get_game_path

home_dir = Path.home()
game_path = get_game_path("1422450")
Game_Config = "GameConfigs"
Game = "Deadlock"

print("Now making subdirectories for config presets")

os.makedirs(rf"{home_dir}\Documents\{Game_Config}", exist_ok=True)
os.makedirs(rf"{home_dir}\Documents\{Game_Config}\{Game}", exist_ok=True)

remote_url = "https://github.com/Vex540/Deadlock-Config-Swapper"
local_path = rf"{home_dir}\Downloads\cloned_repo"
repo = Repo.clone_from(remote_url, local_path)

print(
    rf"{repo} successfully cloned repo. Now moving config presets to proper subdirectories."
)

source_of_potato_folder = rf"{home_dir}\Downloads\cloned_repo\PotatoConfig"
source_of_default_folder = rf"{home_dir}\Downloads\cloned_repo\DefaultConfig"

destination_of_potato_folder = rf"{home_dir}\Documents\{Game_Config}\{Game}\PotatoConfig"
destination_of_default_folder = rf"{home_dir}\Documents\{Game_Config}\{Game}\DefaultConfig"

final_destination_of_potato_config = shutil.copytree(
    source_of_potato_folder, destination_of_potato_folder, dirs_exist_ok=True)
final_destination_of_default_config = shutil.copytree(
    source_of_default_folder,
    destination_of_default_folder,
    dirs_exist_ok=True)
print("config presets moved successfully, removing leftover from git repo.")


def clear_readonly(func, path, exc):
    os.chmod(path, stat.S_IWRITE)
    func(path)


path = rf"{home_dir}\Downloads\cloned_repo"
shutil.rmtree(path, onexc=clear_readonly)

print("choose steam account you wish to swap configs for.")

steam_accounts = Path(rf"C:\Program Files (x86)\Steam\userdata")
choice_of_steam_account = [
    p.name for p in steam_accounts.iterdir() if p.is_dir()
]

if not choice_of_steam_account:
    raise SystemExit("No steam accounts found.")

for number, name in enumerate(choice_of_steam_account, start=1):
    print(f"{number}, {name}")

while True:
    answer = input(
        f"Pick a directory (1-{len(choice_of_steam_account)}): ").strip()

    if not answer.isdigit():
        print("Please enter a number.")
        continue

    index = int(answer)
    if not 1 <= index <= len(choice_of_steam_account):
        print(
            f"Please enter a number between 1 and {len(choice_of_steam_account)}."
        )
        continue

    selected = steam_accounts / choice_of_steam_account[index - 1]
    break

print(f"You picked: {selected}")

print(
    "Now that you have chosen your steam account, would you like to swap to potato or default configuration?"
)
config_choice = input("").strip().lower()

if config_choice == "potato":
    source_gameinfo = Path(
        rf"{home_dir}\Documents\GameConfigs\Deadlock\PotatoConfig\gameinfo.gi")
    destination_gameinfo = Path(fr"{game_path}\game\core\gameinfo.gi")
    source_video = Path(
        rf"{home_dir}\Documents\GameConfigs\Deadlock\PotatoConfig\video.txt")
    destination_video = Path(rf"{selected}\1422450\local\cfg\video.txt")

    shutil.copyfile(source_gameinfo, destination_gameinfo)
    shutil.copyfile(source_video, destination_video)

elif config_choice == "default":
    source_gameinfo = Path(
        rf"{home_dir}\Documents\GameConfigs\Deadlock\DefaultConfig\gameinfo.gi"
    )
    destination_gameinfo = Path(rf"{game_path}\game\core\gameinfo.gi")

    source_video = Path(
        rf"{home_dir}\Documents\GameConfigs\Deadlock\DefaultConfig\video.txt")

    destination_video = Path(rf"{selected}\1422450\local\cfg\video.txt")

    shutil.copyfile(source_gameinfo, destination_gameinfo)
    shutil.copyfile(source_video, destination_video)

    print("Configs have been successfully moved!")
