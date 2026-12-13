# **BEFORE YOU RUN THIS SCRIPT, BACK UP YOUR CURRENT gameinfo.gi and video.txt files!!!!**

# This script assumes your steam library is on your C drive, when I figure out how to implement it working with Steam libraries on a second drive, I will.

### For Windows 
 Your current video.txt file will most likely be at the following path: C:\Program Files (x86)\Steam\userdata\YourSteamIDHere\1422450\local\cfg

 ### For Linux
 your current video.txt file will most likely be at the following path ~/.steam/steam/userdata/YourSteamIDHere/local/cfg for a native steam installs, ~/.var/app/come.valvesoftware.Steam/data/Steam/userdata/YourSteamIDHere/local/cfg for flatpak installs, and ~/snap/steam/common/.local/share/Steam/userdata/YourSteamIDHere/local/cfg for snap installs. 
 
This is just a fun project I decided to make since I change my Deadlock configs quite often, I might eventually add a gui for ease of use for those who aren't comfortable or knowledgable in moving files around their pc.

All this script does is download the config presets I have listed and makes 3 directories in your documents directory. It makes GameConfigs and then a sub directory inside of it, and then 2 sub directories inside of that. The file tree would look like the following: 

Documents/
├─ GameConfigs/
│  ├─ Deadlock/
│  │  ├─ PotatoConfig/
│  │  │  ├─ gameinfo.gi
│  │  │  ├─ video.txt
│  │  ├─ DefaultConfig/
│  │  │  ├─ gameinfo.gi
│  │  │  ├─ video.txt



## Todo:

- [x] Remove steam library hard coded to C drive
- [ ] Add feature to type steam vanity name and have it pick the correct userdata folder for you





I've just recently picked studying Python back up, so this isn't gonna be very optimized, I hope if I eventually open this repo up, that you enjoy it and find use in it <3. 


(\__/)
 (•ㅅ•)
 /   づ
