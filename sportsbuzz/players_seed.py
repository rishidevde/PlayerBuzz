"""
players_seed.py — Initial list of players and sports sources to track.

Add/remove players here. Run `python players_seed.py` to (re)seed the DB.
Aliases let the crawler catch nicknames and shortened names in articles.
"""

from database import init_db, upsert_player, upsert_source

# ── Players ────────────────────────────────────────────────────────────────────

PLAYERS = [
    # Football
    {
        "name": "Cristiano Ronaldo",
        "sport": "Football",
        "nationality": "Portugal",
        "aliases": ["Ronaldo", "CR7", "Siuuu", "Cristiano"],
        "team": "Al Nassr FC",
        "role": "Professional Football Player",
        "bio": "Portuguese professional footballer who plays as a forward. Widely regarded as one of the greatest players of all time, Ronaldo has won five Ballon d'Or awards and four European Golden Shoes. Known for his incredible goal-scoring ability, athleticism, and dedication to the sport.",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/8/8c/Cristiano_Ronaldo_2018.jpg",
        "initials": "CR",
        "avatar_color": "#7c3aed",
        "stat_labels": ["Followers", "Goals", "Trophies", "Ballon d'Or"],
        "stats": {"followers": "850M", "goals": 895, "trophies": 32, "ballonDor": 5}
    },
    {
        "name": "Lionel Messi",
        "sport": "Football",
        "nationality": "Argentina",
        "aliases": ["Messi", "Leo Messi", "La Pulga", "GOAT", "Lionel"],
        "team": "Inter Miami CF",
        "role": "Professional Football Player",
        "bio": "Argentine professional footballer who plays as a forward. Eight-time Ballon d'Or winner and FIFA World Cup champion. Widely regarded as the greatest football player of all time.",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/b/b4/Lionel-Messi-Argentina-2022-FIFA-World-Cup_%28cropped%29.jpg",
        "initials": "LM",
        "avatar_color": "#2563eb",
        "stat_labels": ["Followers", "Goals", "Trophies", "Ballon d'Or"],
        "stats": {"followers": "500M", "goals": 819, "trophies": 45, "ballonDor": 8}
    },
    {
        "name": "Kylian Mbappé",
        "sport": "Football",
        "nationality": "France",
        "aliases": ["Mbappe", "Mbappé", "Donatello", "Kylian"],
        "team": "Real Madrid",
        "role": "Professional Football Player",
        "bio": "French professional footballer. FIFA World Cup winner at age 19. One of the fastest players in the world and France's brightest star.",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/5/57/2019-07-17_SG_Dynamo_Dresden_vs._Paris_Saint-Germain_by_Sandro_Halank%E2%80%93189_%28cropped%29.jpg",
        "initials": "KM",
        "avatar_color": "#0891b2",
        "stat_labels": ["Followers", "Goals", "Trophies", "Assists"],
        "stats": {"followers": "110M", "goals": 374, "trophies": 12, "ballonDor": 0}
    },
    # Cricket
    {
        "name": "Virat Kohli",
        "sport": "Cricket",
        "nationality": "India",
        "aliases": ["Kohli", "King Kohli", "Chiku", "Virat"],
        "team": "India",
        "role": "International Cricketer",
        "bio": "Indian international cricketer. One of the greatest batsmen of the modern era. Former India captain and prolific run scorer across all formats.",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/0/0b/Virat_Kohli_smiling_at_a_press_conference_in_2016.jpg",
        "initials": "VK",
        "avatar_color": "#0891b2",
        "stat_labels": ["Followers", "Centuries", "Trophies", "Test Wins"],
        "stats": {"followers": "260M", "goals": 80, "trophies": 3, "ballonDor": 0}
    },
    {
        "name": "MS Dhoni",
        "sport": "Cricket",
        "nationality": "India",
        "aliases": ["MSD", "Mahi", "Captain Cool", "Dhoni"],
        "team": "Chennai Super Kings",
        "role": "International Cricketer",
        "bio": "Former Indian international cricketer. One of the greatest wicket-keeper batsmen ever. Led India to World Cup victories in 2007, 2010, and 2011.",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/3/3c/MS_Dhoni_2011.jpg",
        "initials": "MD",
        "avatar_color": "#059669",
        "stat_labels": ["Followers", "Centuries", "Trophies", "Series Wins"],
        "stats": {"followers": "42M", "goals": 16, "trophies": 9, "ballonDor": 0}
    },
    # Basketball
    {
        "name": "LeBron James",
        "sport": "Basketball",
        "nationality": "USA",
        "aliases": ["LeBron", "King James", "The King", "LBJ"],
        "team": "Los Angeles Lakers",
        "role": "Professional Basketball Player",
        "bio": "Four-time NBA champion and two-time Olympic gold medalist. The all-time NBA points leader.",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/c/cf/LeBron_James_crop.jpg",
        "initials": "LJ",
        "avatar_color": "#d97706",
        "stat_labels": ["Followers", "Points", "Championships", "MVPs"],
        "stats": {"followers": "160M", "goals": 40382, "trophies": 4, "ballonDor": 0}
    },
    {
        "name": "Kevin Durant",
        "sport": "Basketball",
        "nationality": "USA",
        "aliases": ["Durant", "KD", "Slim Reaper"],
        "team": "Phoenix Suns",
        "role": "Professional Basketball Player",
        "bio": "American professional basketball player. Two-time NBA champion and Finals MVP. One of the most skilled scorers in NBA history.",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/8/8c/Kevin_Durant_-_Thunder_%28cropped%29.jpg",
        "initials": "KD",
        "avatar_color": "#d97706",
        "stat_labels": ["Followers", "Points", "Championships", "MVPs"],
        "stats": {"followers": "20M", "goals": 28070, "trophies": 2, "ballonDor": 0}
    },
    # Tennis
    {
        "name": "Serena Williams",
        "sport": "Tennis",
        "nationality": "USA",
        "aliases": ["Serena", "Queen of the Court"],
        "team": "USA",
        "role": "Professional Tennis Player",
        "bio": "American professional tennis player. 23-time Grand Slam singles champion. Widely considered the greatest female tennis player of all time.",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/a/a5/Serena_Williams_at_the_2013_US_Open.jpg",
        "initials": "SW",
        "avatar_color": "#059669",
        "stat_labels": ["Followers", "Grand Slams", "Titles", "WTA No.1"],
        "stats": {"followers": "15M", "goals": 23, "trophies": 73, "ballonDor": 0}
    },
    {
        "name": "Lewis Hamilton",
        "sport": "Formula 1",
        "nationality": "UK",
        "aliases": ["Hamilton", "LH44"],
        "team": "Ferrari",
        "role": "Formula 1 Driver",
        "bio": "British racing driver. Seven-time Formula 1 World Champion. Holds records for most wins and pole positions in F1 history.",
        "image_url": "https://upload.wikimedia.org/wikipedia/commons/1/18/Lewis_Hamilton_2016_Malaysia_2.jpg",
        "initials": "LH",
        "avatar_color": "#dc2626",
        "stat_labels": ["Followers", "Wins", "Championships", "Poles"],
        "stats": {"followers": "32M", "goals": 103, "trophies": 7, "ballonDor": 0}
    },
]


# ── Sports news / stats sources to crawl ──────────────────────────────────────
# Format: (display_name, base_url, sport_filter, source_type)
# sport_filter = None means it covers multiple sports

SOURCES = [
    # Multi-sport news
    ("ESPN",             "https://www.espn.com/football",  "Football",   "news"),
    ("BBC Sport",        "https://www.bbc.com/sport/football", "Football", "news"),
    ("Sky Sports",       "https://www.skysports.com/football", "Football", "news"),

    # Cricket
    ("Cricbuzz",         "https://www.cricbuzz.com/cricket-news", "Cricket",    "news"),
    ("ESPNcricinfo",     "https://www.espncricinfo.com/cricket-news", "Cricket", "news"),

    # Football
    ("Goal.com",         "https://www.goal.com/en/news",  "Football",   "news"),
    ("90min",            "https://www.90min.com/posts",   "Football",   "news"),

    # Basketball
    ("Bleacher Report",  "https://bleacherreport.com/nba", "Basketball", "news"),
]


def seed():
    init_db()

    print(f"[Seed] Adding {len(PLAYERS)} players ...")
    for p in PLAYERS:
        pid = upsert_player(
            name=p["name"],
            sport=p["sport"],
            nationality=p.get("nationality"),
            aliases=p.get("aliases"),
            team=p.get("team"),
            role=p.get("role"),
            bio=p.get("bio"),
            image_url=p.get("image_url"),
            initials=p.get("initials"),
            avatar_color=p.get("avatar_color"),
            stat_labels=p.get("stat_labels"),
            stats=p.get("stats")
        )
        safe_name = p["name"].encode("ascii", "replace").decode("ascii")
        print(f"  [{p['sport']}] {safe_name} -> id={pid}")

    print(f"[Seed] Adding {len(SOURCES)} sources ...")
    for sname, base_url, sport, stype in SOURCES:
        sid = upsert_source(sname, base_url, sport, stype)
        print(f"  [{stype}] {sname} -> id={sid}")

    print("[Seed] Done")


if __name__ == "__main__":
    seed()
