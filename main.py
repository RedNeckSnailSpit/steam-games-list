import requests
import json
import os

CONFIG_FILE = 'steam_config.json'


def load_config():
    """Load configuration from file if it exists."""
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, 'r') as f:
            return json.load(f)
    return {}


def save_config(api_key, steam_id):
    """Save configuration to file."""
    config = {
        'api_key': api_key,
        'steam_id': steam_id
    }
    with open(CONFIG_FILE, 'w') as f:
        json.dump(config, f, indent=2)
    print(f"Configuration saved to {CONFIG_FILE}\n")


def setup_config():
    """Interactive setup for first-time users."""
    print("=" * 60)
    print("STEAM GAMES LIST GENERATOR - FIRST TIME SETUP")
    print("=" * 60)
    print()

    print("STEP 1: Get your Steam API Key")
    print("  1. Visit: https://steamcommunity.com/dev/apikey")
    print("  2. Log in with your Steam account")
    print("  3. Enter any domain name (e.g., 'localhost')")
    print("  4. Copy the API key shown")
    print()
    api_key = input("Paste your Steam API Key here: ").strip()
    print()

    print("STEP 2: Get your Steam ID")
    print("  1. Visit: https://steamid.io/")
    print("  2. Paste your Steam profile URL")
    print("  3. Copy the 'steamID64' number")
    print()
    print("  OR find your profile URL and paste it here")
    print("  (e.g., https://steamcommunity.com/id/yourname)")
    print()
    steam_id = input("Paste your Steam ID or profile URL here: ").strip()

    # Extract Steam ID from URL if provided
    if 'steamcommunity.com' in steam_id:
        print("\nNote: You provided a URL. Please use https://steamid.io/")
        print("to convert it to a steamID64 (a long number).")
        steam_id = input("Paste your steamID64 here: ").strip()

    print()
    save_config(api_key, steam_id)
    return api_key, steam_id


def get_steam_games(steam_id, api_key):
    """
    Fetch all games owned by a Steam user and save to a text file.

    Args:
        steam_id: Steam ID (64-bit)
        api_key: Steam Web API key
    """
    url = f"http://api.steampowered.com/IPlayerService/GetOwnedGames/v0001/"

    params = {
        'key': api_key,
        'steamid': steam_id,
        'include_appinfo': 1,
        'format': 'json'
    }

    try:
        print("Fetching games from Steam...")
        response = requests.get(url, params=params)
        response.raise_for_status()

        data = response.json()

        if 'response' not in data or 'games' not in data['response']:
            print("\nERROR: No games found or profile is private.")
            print("Make sure your Steam profile game details are set to PUBLIC:")
            print("  Steam → Profile → Edit Profile → Privacy Settings")
            print("  → Game details → Public")
            return

        games = data['response']['games']
        game_count = data['response']['game_count']

        print(f"Found {game_count} games!")

        # Sort games alphabetically by name
        games.sort(key=lambda x: x['name'])

        # Write to file
        with open('steam_games_list.txt', 'w', encoding='utf-8') as f:
            f.write(f"Steam Games List\n")
            f.write(f"Total Games: {game_count}\n")
            f.write("=" * 50 + "\n\n")

            for game in games:
                f.write(f"{game['name']}\n")

        print(f"\n✓ Successfully saved {game_count} games to 'steam_games_list.txt'")

    except requests.exceptions.RequestException as e:
        print(f"\nERROR: Failed to fetch data from Steam API")
        print(f"Details: {e}")
        print("\nTry running the script again or check your API key and Steam ID.")
    except Exception as e:
        print(f"\nERROR: An unexpected error occurred: {e}")


def main():
    """Main function to run the script."""
    config = load_config()

    # Check if we need to set up or reconfigure
    if not config.get('api_key') or not config.get('steam_id'):
        api_key, steam_id = setup_config()
    else:
        print("Using existing configuration from steam_config.json")
        print("(Delete this file to reconfigure)\n")
        api_key = config['api_key']
        steam_id = config['steam_id']

    get_steam_games(steam_id, api_key)


if __name__ == "__main__":
    main()