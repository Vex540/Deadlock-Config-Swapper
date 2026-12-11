import os
import shutil
from pathlib import Path

user = os.getlogin()

print("choose steam account you wish to swap configs for.")

steam_accounts = Path(f"/home/{user}/.steam/steam/userdata")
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
            f"Please enter a number between 1 and {len(choice-of_steam_account)}."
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
        f"/home/{user}/Documents/GameConfigs/Deadlock/PotatoConfig/gameinfo.gi"
    )
    destination_gameinfo = Path(
        f"/home/{user}/Steam_Games/steamapps/common/Deadlock/game/core/gameinfo.gi"
    )
    source_video = Path(
        f"/home/{user}/Documents/GameConfigs/Deadlock/PotatoConfig/video.txt")
    destination_video = Path(f"{selected}/1422450/local/cfg/video.txt")

    shutil.copyfile(source_gameinfo, destination_gameinfo)
    shutil.copyfile(source_video, destination_video)

elif config_choice == "default":
    source_gameinfo = Path(
        f"/home/{user}/Documents/GameConfigs/Deadlock/DefaultConfig/gameinfo.gi"
    )
    destination_gameinfo = Path(
        f"/home/{user}/Steam_Games/steamapps/common/Deadlock/game/core/gameinfo.gi"
    )
    source_video = Path(
        f"/home/{user}/Documents/GameConfigs/Deadlock/DefaultConfig/video.txt")
    destination_video = Path(f"{selected}/1422450/local/cfg/video.txt")

    shutil.copyfile(source_gameinfo, destination_gameinfo)
    shutil.copyfile(source_video, destination_video)
