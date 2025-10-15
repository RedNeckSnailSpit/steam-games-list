# Steam Games List Generator

Simple tool to export your Steam games to a text file.

## Installation
```bash
pip install requests
```

## Usage
```bash
python steam_games_lister.py
```

First time? The script will guide you through setup. You'll need:
1. A Steam API key (get one at https://steamcommunity.com/dev/apikey)
2. Your Steam ID (find it at https://steamid.io/)

That's it! Your games will be saved to `steam_games_list.txt`

## Note
Your Steam profile's "Game details" must be set to Public for this to work.