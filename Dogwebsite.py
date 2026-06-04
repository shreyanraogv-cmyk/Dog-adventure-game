import streamlit as st
import random

st.set_page_config(page_title="🐕 Paw & Beyond", page_icon="🐾", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Fredoka+One&family=Nunito:wght@400;600;700;800&display=swap');

:root {
  --cream:   #fdf6e3;
  --brown:   #8b5e3c;
  --dbrown:  #5c3a1e;
  --amber:   #f59e0b;
  --green:   #22c55e;
  --dgreen:  #166534;
  --red:     #ef4444;
  --blue:    #3b82f6;
  --sky:     #e0f2fe;
  --sand:    #fde68a;
  --bark:    #92400e;
}

html, body, [class*="css"] {
  font-family: 'Nunito', sans-serif;
  background: var(--cream);
  color: var(--dbrown);
}
.stApp { background: linear-gradient(180deg, #87CEEB 0%, #98D8C8 30%, #fdf6e3 60%); min-height: 100vh; }
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 1rem 2rem 4rem; max-width: 1000px; }

.game-title {
  font-family: 'Fredoka One', cursive;
  font-size: 52px;
  color: var(--brown);
  text-shadow: 3px 3px 0 var(--sand), 5px 5px 0 rgba(0,0,0,.1);
  text-align: center;
  line-height: 1;
  margin-bottom: 4px;
}
.game-subtitle {
  text-align: center;
  color: var(--bark);
  font-size: 15px;
  font-weight: 700;
  letter-spacing: .1em;
  margin-bottom: 1.5rem;
}

.scene-box {
  background: linear-gradient(135deg, #fffbeb, #fef9c3);
  border: 3px solid var(--amber);
  border-radius: 20px;
  padding: 28px 32px;
  margin-bottom: 18px;
  box-shadow: 0 8px 32px rgba(139,94,60,.15), inset 0 1px 0 rgba(255,255,255,.8);
  position: relative;
  overflow: hidden;
}
.scene-box::before {
  content: '';
  position: absolute; top: 0; left: 0; right: 0; height: 4px;
  background: linear-gradient(90deg, #f59e0b, #f97316, #ef4444, #f59e0b);
}
.scene-emoji { font-size: 64px; text-align: center; display: block; margin-bottom: 12px; }
.scene-location {
  font-family: 'Fredoka One', cursive;
  font-size: 22px;
  color: var(--brown);
  text-align: center;
  margin-bottom: 10px;
  letter-spacing: .03em;
}
.scene-text {
  font-size: 16px;
  line-height: 1.75;
  color: var(--dbrown);
  text-align: center;
  max-width: 680px;
  margin: 0 auto;
}

.stats-wrap {
  display: flex;
  gap: 12px;
  margin-bottom: 16px;
  flex-wrap: wrap;
}
.stat-pill {
  background: white;
  border: 2px solid var(--amber);
  border-radius: 50px;
  padding: 8px 18px;
  font-weight: 800;
  font-size: 14px;
  display: flex;
  align-items: center;
  gap: 6px;
  box-shadow: 0 2px 8px rgba(0,0,0,.08);
  flex: 1;
  justify-content: center;
  min-width: 120px;
}
.stat-health { border-color: #ef4444; color: #ef4444; }
.stat-hunger { border-color: #f59e0b; color: #b45309; }
.stat-energy { border-color: #3b82f6; color: #1d4ed8; }
.stat-happy  { border-color: #22c55e; color: #166534; }
.stat-coins  { border-color: #a78bfa; color: #6d28d9; }
.stat-xp     { border-color: #f97316; color: #c2410c; }

.stButton > button {
  font-family: 'Nunito', sans-serif !important;
  font-weight: 800 !important;
  font-size: 15px !important;
  border-radius: 14px !important;
  padding: 14px 10px !important;
  width: 100% !important;
  transition: all .15s ease !important;
  border: 2px solid var(--amber) !important;
  background: white !important;
  color: var(--dbrown) !important;
  box-shadow: 0 4px 0 var(--amber) !important;
}
.stButton > button:hover {
  transform: translateY(-2px) !important;
  box-shadow: 0 6px 0 var(--amber) !important;
  background: #fffbeb !important;
}
.stButton > button:active {
  transform: translateY(2px) !important;
  box-shadow: 0 2px 0 var(--amber) !important;
}

.inv-wrap {
  background: white;
  border: 2px solid var(--amber);
  border-radius: 16px;
  padding: 16px;
  margin-bottom: 14px;
}
.inv-title {
  font-family: 'Fredoka One', cursive;
  font-size: 18px;
  color: var(--brown);
  margin-bottom: 10px;
}
.inv-items { display: flex; flex-wrap: wrap; gap: 8px; }
.inv-item {
  background: var(--cream);
  border: 1px solid #e5c97a;
  border-radius: 8px;
  padding: 6px 12px;
  font-size: 13px;
  font-weight: 700;
  color: var(--dbrown);
}

.log-box {
  background: rgba(255,255,255,.6);
  border: 2px dashed #d4a762;
  border-radius: 14px;
  padding: 14px 18px;
  max-height: 180px;
  overflow-y: auto;
  font-size: 13px;
  color: var(--bark);
  line-height: 1.7;
}

.badge-wrap { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 10px; }
.badge {
  background: linear-gradient(135deg, #fef3c7, #fde68a);
  border: 2px solid #f59e0b;
  border-radius: 50px;
  padding: 4px 14px;
  font-size: 12px;
  font-weight: 800;
  color: #92400e;
}

.event-box {
  background: linear-gradient(135deg, #ecfdf5, #d1fae5);
  border: 3px solid #22c55e;
  border-radius: 18px;
  padding: 22px 28px;
  text-align: center;
  margin-bottom: 16px;
  font-size: 15px;
  font-weight: 700;
  color: #166534;
}
.event-box.danger { background: linear-gradient(135deg, #fef2f2, #fecaca); border-color: #ef4444; color: #991b1b; }
.event-box.neutral { background: linear-gradient(135deg, #eff6ff, #dbeafe); border-color: #3b82f6; color: #1e3a8a; }

.dog-card {
  background: white;
  border: 3px solid transparent;
  border-radius: 18px;
  padding: 20px;
  text-align: center;
  cursor: pointer;
  transition: all .2s;
}
.dog-card:hover { border-color: var(--amber); transform: translateY(-3px); box-shadow: 0 8px 20px rgba(0,0,0,.1); }
.dog-card.selected { border-color: var(--green); background: #f0fdf4; }
.dog-emoji { font-size: 56px; }
.dog-name { font-family: 'Fredoka One', cursive; font-size: 18px; color: var(--brown); margin-top: 6px; }
.dog-desc { font-size: 12px; color: #6b7280; margin-top: 4px; }

.prog-bar-wrap { margin: 4px 0; }
.prog-bar-bg { background: #e5e7eb; border-radius: 50px; height: 10px; overflow: hidden; }
.prog-bar-fill { height: 100%; border-radius: 50px; transition: width .4s ease; }

.gameover {
  text-align: center;
  padding: 40px;
  background: linear-gradient(135deg, #fef2f2, #fee2e2);
  border: 3px solid #ef4444;
  border-radius: 24px;
  margin: 20px 0;
}
.gamewin {
  text-align: center;
  padding: 40px;
  background: linear-gradient(135deg, #ecfdf5, #d1fae5);
  border: 3px solid #22c55e;
  border-radius: 24px;
  margin: 20px 0;
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# GAME DATA
# ─────────────────────────────────────────────

DOGS = [
    {"id":"lab",  "emoji":"🦮", "name":"Labrador Leo",       "desc":"Friendly & brave. +1 Charm",    "bonus":"charm"},
    {"id":"indie","emoji":"🐕", "name":"Indie the Street Dog","desc":"Street-smart & tough. +1 Luck", "bonus":"luck"},
    {"id":"husky","emoji":"🐺", "name":"Husky Hina",          "desc":"Fast & energetic. +1 Speed",    "bonus":"speed"},
    {"id":"pug",  "emoji":"🐶", "name":"Pug Pankaj",          "desc":"Cute & cunning. +1 Sniff",      "bonus":"sniff"},
    {"id":"dober","emoji":"🦴", "name":"Doberman Deva",        "desc":"Fierce & loyal. +1 Strength",  "bonus":"strength"},
]

LOCATIONS = [
    {"id":"park",    "emoji":"🌳", "name":"Sunny Park"},
    {"id":"market",  "emoji":"🛒", "name":"Busy Market"},
    {"id":"beach",   "emoji":"🏖️", "name":"Golden Beach"},
    {"id":"forest",  "emoji":"🌲", "name":"Mystic Forest"},
    {"id":"temple",  "emoji":"🛕", "name":"Ancient Temple"},
    {"id":"railway", "emoji":"🚂", "name":"Railway Station"},
    {"id":"farm",    "emoji":"🌾", "name":"Golden Farm"},
    {"id":"city",    "emoji":"🏙️", "name":"Big City Streets"},
    {"id":"cave",    "emoji":"🕳️", "name":"Mysterious Cave"},
    {"id":"palace",  "emoji":"🏯", "name":"Royal Palace"},
]

EVENTS = {
    "park": [
        {"text":"🐿️ A squirrel darts past! Your nose twitches. What do you do?",
         "choices":[
           ("🏃 Chase it! (Energy -10, XP+15)","chase_squirrel"),
           ("😌 Ignore it and sniff flowers (Happiness+10)","sniff_flowers"),
           ("🤝 Approach slowly — it might be friendly (Coins+5)","befriend_squirrel"),
         ]},
        {"text":"👧 A little girl offers you a biscuit. She looks nervous.",
         "choices":[
           ("🐾 Wag your tail and eat gently (Happiness+15, Hunger-15)","gentle_eat"),
           ("🐕 Jump up excitedly — oops! (Hunger-20, Happiness+5, XP+5)","jump_excited"),
           ("😤 Walk away proudly (XP+5)","walk_away"),
         ]},
        {"text":"💧 You find a muddy puddle glimmering in the sun.",
         "choices":[
           ("🛀 Splash and roll around! (Energy+10, Happiness+20)","mud_roll"),
           ("🤔 Sniff it carefully — smells fishy (Coins+10)","sniff_puddle"),
           ("🚶 Step around it politely","skip_puddle"),
         ]},
    ],
    "market": [
        {"text":"🍗 The butcher drops a bone! It rolls toward you.",
         "choices":[
           ("⚡ Snatch it before anyone sees! (Hunger-25, Risk!)","snatch_bone"),
           ("🪑 Sit and beg adorably (Hunger-20, Happiness+10)","beg_bone"),
           ("🔔 Alert the butcher — good dog! (Coins+15, XP+10)","alert_butcher"),
         ]},
        {"text":"😡 A vegetable vendor shoos you away aggressively.",
         "choices":[
           ("😤 Bark back defiantly (XP+10)","bark_back"),
           ("🏃 Run away quickly (Energy-10)","run_away"),
           ("🥺 Give the saddest puppy eyes ever (Coins+5)","puppy_eyes"),
         ]},
        {"text":"👃 You smell something incredible from a food stall.",
         "choices":[
           ("🍛 Follow the scent trail (Hunger-20, XP+15)","follow_scent"),
           ("🎭 Perform tricks for food (Hunger-15, Happiness+15)","perform_tricks"),
           ("😴 Nap nearby and wait for scraps (Energy+20, Hunger-10)","wait_scraps"),
         ]},
    ],
    "beach": [
        {"text":"🌊 Big waves crash on the shore. A crab scuttles by.",
         "choices":[
           ("🦀 Paw at the crab! (Health-10, XP+10)","paw_crab"),
           ("🌊 Zoom into the waves! (Energy-20, Happiness+25)","swim_waves"),
           ("🐾 Dig a hole in the sand (Coins+8, Happiness+10)","dig_sand"),
         ]},
        {"text":"🎾 A tennis ball bobs in shallow water.",
         "choices":[
           ("💦 Wade in and fetch it! (Energy-15, Happiness+20)","fetch_ball"),
           ("🐕 Bark at it from shore (Happiness+5)","bark_ball"),
           ("🏃 Sprint along the beach instead (Energy-10, XP+15)","beach_sprint"),
         ]},
    ],
    "forest": [
        {"text":"🐍 A snake slithers across your path. It looks at you coolly.",
         "choices":[
           ("🚨 Bark loudly to warn others (XP+15)","warn_snake"),
           ("🤫 Freeze and let it pass (XP+10)","freeze_snake"),
           ("🏃 Turn and run! (Energy-20)","run_snake"),
         ]},
        {"text":"🍄 You find a glowing mushroom. It smells strange.",
         "choices":[
           ("👃 Sniff it closely (Random effect!)","sniff_mushroom"),
           ("🐾 Mark it with your scent (XP+5)","mark_mushroom"),
           ("🙈 Back away carefully (safe)","ignore_mushroom"),
         ]},
        {"text":"🐦 A wounded bird lies on the forest floor.",
         "choices":[
           ("🐾 Guard it gently from predators (XP+20)","guard_bird"),
           ("🏃 Run to find a human (Coins+15, Happiness+15)","find_human"),
           ("😞 Continue your journey","ignore_bird"),
         ]},
    ],
    "temple": [
        {"text":"🛕 A priest offers you prasad (sacred food offering).",
         "choices":[
           ("🙏 Accept graciously (Hunger-15, Happiness+20)","accept_prasad"),
           ("🐕 Sniff and walk away (XP+5)","sniff_prasad"),
           ("🌸 Sit quietly in meditation (XP+25, Energy+15)","meditate"),
         ]},
        {"text":"🔔 Temple bells ring loudly. It startles you!",
         "choices":[
           ("🎶 Howl along with the bells (Happiness+15, XP+10)","howl_bells"),
           ("😨 Hide behind a pillar (Energy+10)","hide_bells"),
           ("🐕 Investigate the sound bravely (XP+20)","investigate_bells"),
         ]},
    ],
    "railway": [
        {"text":"🚂 A train roars past. The wind nearly knocks you over!",
         "choices":[
           ("🏃 Sprint alongside it (Energy-25, XP+20)","race_train"),
           ("😤 Bark at it defiantly (Happiness+10)","bark_train"),
           ("😌 Watch calmly (XP+5)","watch_train"),
         ]},
        {"text":"🧳 A traveler drops their lunch bag on the platform.",
         "choices":[
           ("🍱 Investigate the bag (Hunger-20)","open_bag"),
           ("🔔 Alert the traveler (Coins+20, XP+15)","alert_traveler"),
           ("😴 Sleep on the warm platform (Energy+25)","sleep_platform"),
         ]},
    ],
    "farm": [
        {"text":"🐄 Cows graze peacefully. One moos at you curiously.",
         "choices":[
           ("🐄 Moo back! (Happiness+20, XP+10)","moo_back"),
           ("🏃 Herd the cows like a pro (XP+30, Energy-20)","herd_cows"),
           ("🌾 Roll in the hay (Energy+20, Happiness+15)","roll_hay"),
         ]},
        {"text":"🐓 A rooster crows and challenges you.",
         "choices":[
           ("🐕 Stand your ground! (XP+15)","stand_rooster"),
           ("🏃 Chase it around the farm! (Energy-15, Happiness+20)","chase_rooster"),
           ("😌 Ignore the rooster drama (XP+5)","ignore_rooster"),
         ]},
    ],
    "city": [
        {"text":"🚗 Rush-hour traffic roars. You need to cross the road.",
         "choices":[
           ("🚦 Wait at the signal like a good dog (XP+15)","wait_signal"),
           ("🏃 Dart between cars! (Energy-20, Health-20)","dart_traffic"),
           ("🐾 Find an overpass (Coins+5)","find_overpass"),
         ]},
        {"text":"👮 A police officer spots you. Uh oh!",
         "choices":[
           ("🎭 Sit and look adorable (Coins+10)","look_adorable"),
           ("🏃 Run down an alley (Energy-15)","run_alley"),
           ("🤝 Walk up and make friends (XP+20, Happiness+10)","befriend_cop"),
         ]},
    ],
    "cave": [
        {"text":"🦇 Bats swarm from the darkness! Your instincts kick in.",
         "choices":[
           ("🐕 Bark and scatter them (Energy-10, XP+15)","scatter_bats"),
           ("🤫 Stay perfectly still (XP+10)","stay_still"),
           ("🏃 Sprint out of the cave! (Energy-20)","flee_bats"),
         ]},
        {"text":"💎 A glittering object catches your eye in the cave.",
         "choices":[
           ("🐾 Dig it out! (Coins+30, Energy-20)","dig_treasure"),
           ("👃 Sniff it cautiously (XP+10)","sniff_treasure"),
           ("🚶 Leave it — not yours to take (XP+15)","leave_treasure"),
         ]},
    ],
    "palace": [
        {"text":"👑 The royal guard spots you wandering the palace grounds.",
         "choices":[
           ("🎭 Perform your best tricks (Coins+25, XP+20)","trick_guard"),
           ("🏃 Sneak past while they're distracted (XP+15, Energy-10)","sneak_past"),
           ("🐕 Act like you belong here (XP+25)","act_royal"),
         ]},
        {"text":"🌹 A royal garden with the most incredible smells in the world.",
         "choices":[
           ("🌸 Roll in the flowers (Happiness+30)","roll_flowers"),
           ("🍖 Find the royal kitchen (Hunger-30, Coins+10)","find_kitchen"),
           ("😴 Nap in the royal shade (Energy+30)","royal_nap"),
         ]},
    ],
}

ITEMS = {
    "Tennis Ball":    {"emoji":"🎾", "effect":"energy",    "value":15},
    "Bone":           {"emoji":"🦴", "effect":"hunger",    "value":25},
    "Biscuit":        {"emoji":"🍪", "effect":"happiness", "value":20},
    "Mango":          {"emoji":"🥭", "effect":"health",    "value":15},
    "Water Bottle":   {"emoji":"💧", "effect":"energy",    "value":20},
    "Shiny Coin":     {"emoji":"🪙", "effect":"coins",     "value":10},
    "Flower Garland": {"emoji":"🌸", "effect":"happiness", "value":25},
    "Ancient Bone":   {"emoji":"🏺", "effect":"xp",        "value":50},
    "Royal Treat":    {"emoji":"👑", "effect":"all",       "value":15},
}

RANDOM_EVENTS = [
    ("🎉 Lucky find! You dug up a hidden bone!", {"hunger":-20, "coins":5}),
    ("🌧️ Sudden monsoon rain! You get soaked.", {"energy":-15, "happiness":-10}),
    ("😺 A friendly cat shares their food with you.", {"hunger":-15, "happiness":10}),
    ("👧 Kids throw stones at you!", {"health":-15, "happiness":-20}),
    ("🦮 Another dog challenges you to a chase race!", {"energy":-20, "xp":20}),
    ("🍌 You find a banana on the ground.", {"hunger":-10, "happiness":5}),
    ("⭐ You help a lost puppy find its mom!", {"xp":30, "happiness":20}),
    ("🔥 You warn a family about a gas leak!", {"xp":40, "coins":25, "happiness":30}),
    ("🐝 Ow! A bee sting on your nose!", {"health":-10}),
    ("🌈 A rainbow appears after rain — magical moment!", {"happiness":25, "xp":10}),
]

SHOP_ITEMS = {
    "Bone": 15, "Biscuit": 10, "Water Bottle": 12,
    "Mango": 8, "Flower Garland": 20, "Royal Treat": 35,
}

BADGES = {
    "First Steps":    "🐾",
    "Explorer":       "🗺️",
    "Brave Heart":    "🦁",
    "Protector":      "🛡️",
    "Market Pro":     "🛒",
    "Beach Lover":    "🏖️",
    "Forest Walker":  "🌲",
    "Temple Devotee": "🛕",
    "City Slicker":   "🏙️",
    "Cave Crawler":   "🕳️",
    "Royal Guest":    "👑",
    "Legend":         "⭐",
}

# ─────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────

def clamp(val, mn=0, mx=100):
    return max(mn, min(mx, val))

def add_log(msg):
    st.session_state.log.insert(0, msg)
    st.session_state.log = st.session_state.log[:20]

def apply_effect(key, val):
    s = st.session_state
    if key == "health":      s.health    = clamp(s.health + val)
    elif key == "hunger":    s.hunger    = clamp(s.hunger + val)
    elif key == "energy":    s.energy    = clamp(s.energy + val)
    elif key == "happiness": s.happiness = clamp(s.happiness + val)
    elif key == "coins":     s.coins     = max(0, s.coins + val)
    elif key == "xp":        s.xp       += val
    elif key == "all":
        for k in ["health", "hunger", "energy", "happiness"]:
            apply_effect(k, val)

def check_level():
    s = st.session_state
    lvl = 1 + s.xp // 100
    if lvl > s.level:
        s.level = lvl
        add_log(f"🎊 LEVEL UP! You're now Level {lvl}!")
        s.health = min(100, s.health + 20)

def check_badges():
    s = st.session_state
    if s.locations_visited >= 5 and "Explorer" not in s.badges:
        s.badges.append("Explorer")
        add_log("🗺️ Badge earned: Explorer!")
    if s.locations_visited >= len(LOCATIONS) and "Legend" not in s.badges:
        s.badges.append("Legend")
        add_log("⭐ Badge earned: LEGEND!")
    if s.level >= 5 and "Brave Heart" not in s.badges:
        s.badges.append("Brave Heart")
        add_log("🦁 Badge earned: Brave Heart!")

def init_game(dog):
    st.session_state.update({
        "game_started":      True,
        "dog":               dog,
        "health":            100,
        "hunger":            100,
        "energy":            100,
        "happiness":         100,
        "coins":             20,
        "xp":                0,
        "level":             1,
        "inventory":         [],
        "badges":            ["First Steps"],
        "location":          random.choice(LOCATIONS),
        "event":             None,
        "log":               ["🐾 Your adventure begins!"],
        "turn":              0,
        "game_over":         False,
        "game_won":          False,
        "visited":           set(),
        "random_event_msg":  None,
        "locations_visited": 0,
    })
    # Pick first event
    loc_id = st.session_state.location["id"]
    st.session_state.event = random.choice(EVENTS.get(loc_id, EVENTS["park"]))
    st.session_state.visited.add(loc_id)
    st.session_state.locations_visited = 1

def handle_choice(choice_id, event):
    s = st.session_state

    outcomes = {
        # Park
        "chase_squirrel":    [("xp",15),  ("energy",-10)],
        "sniff_flowers":     [("happiness",10)],
        "befriend_squirrel": [("coins",5), ("happiness",10)],
        "gentle_eat":        [("happiness",15), ("hunger",-15)],
        "jump_excited":      [("hunger",-20), ("happiness",5), ("xp",5)],
        "walk_away":         [("xp",5)],
        "mud_roll":          [("energy",10), ("happiness",20)],
        "sniff_puddle":      [("coins",10)],
        "skip_puddle":       [("xp",3)],
        # Market
        "snatch_bone":       [("hunger",-25), ("health",-10)],
        "beg_bone":          [("hunger",-20), ("happiness",10)],
        "alert_butcher":     [("coins",15), ("xp",10)],
        "bark_back":         [("energy",-5), ("happiness",-5), ("xp",10)],
        "run_away":          [("energy",-10)],
        "puppy_eyes":        [("coins",5), ("happiness",10)],
        "follow_scent":      [("hunger",-20), ("xp",15)],
        "perform_tricks":    [("hunger",-15), ("happiness",15)],
        "wait_scraps":       [("energy",20), ("hunger",-10)],
        # Beach
        "paw_crab":          [("xp",10), ("health",-10)],
        "swim_waves":        [("energy",-20), ("happiness",25)],
        "dig_sand":          [("coins",8), ("happiness",10)],
        "fetch_ball":        [("energy",-15), ("happiness",20)],
        "bark_ball":         [("happiness",5)],
        "beach_sprint":      [("energy",-10), ("xp",15)],
        # Forest
        "warn_snake":        [("xp",15), ("happiness",-5)],
        "freeze_snake":      [("xp",10)],
        "run_snake":         [("energy",-20)],
        "sniff_mushroom":    [("health", random.choice([-15,15,0])), ("xp",5)],
        "mark_mushroom":     [("xp",5)],
        "ignore_mushroom":   [("xp",3)],
        "guard_bird":        [("xp",20)],
        "find_human":        [("coins",15), ("happiness",15)],
        "ignore_bird":       [],
        # Temple
        "accept_prasad":     [("hunger",-15), ("happiness",20), ("xp",10)],
        "sniff_prasad":      [("xp",5)],
        "meditate":          [("xp",25), ("energy",15)],
        "howl_bells":        [("happiness",15), ("xp",10)],
        "hide_bells":        [("energy",10)],
        "investigate_bells": [("xp",20)],
        # Railway
        "race_train":        [("energy",-25), ("xp",20)],
        "bark_train":        [("happiness",10)],
        "watch_train":       [("xp",5)],
        "open_bag":          [("hunger",-20), ("coins", random.randint(0,15))],
        "alert_traveler":    [("coins",20), ("xp",15)],
        "sleep_platform":    [("energy",25)],
        # Farm
        "moo_back":          [("happiness",20), ("xp",10)],
        "herd_cows":         [("xp",30), ("energy",-20)],
        "roll_hay":          [("energy",20), ("happiness",15)],
        "stand_rooster":     [("xp",15)],
        "chase_rooster":     [("energy",-15), ("happiness",20)],
        "ignore_rooster":    [("xp",5)],
        # City
        "wait_signal":       [("xp",15)],
        "dart_traffic":      [("energy",-20), ("health",-20)],
        "find_overpass":     [("coins",5)],
        "look_adorable":     [("coins",10)],
        "run_alley":         [("energy",-15)],
        "befriend_cop":      [("xp",20), ("happiness",10)],
        # Cave
        "scatter_bats":      [("energy",-10), ("xp",15)],
        "stay_still":        [("xp",10)],
        "flee_bats":         [("energy",-20)],
        "dig_treasure":      [("coins",30), ("energy",-20)],
        "sniff_treasure":    [("xp",10)],
        "leave_treasure":    [("xp",15)],
        # Palace
        "trick_guard":       [("coins",25), ("xp",20)],
        "sneak_past":        [("xp",15), ("energy",-10)],
        "act_royal":         [("xp",25)],
        "roll_flowers":      [("happiness",30), ("health",-10)],
        "find_kitchen":      [("hunger",-30), ("coins",10)],
        "royal_nap":         [("energy",30)],
    }

    effects = outcomes.get(choice_id, [])
    msg_parts = []
    for key, val in effects:
        apply_effect(key, val)
        msg_parts.append(f"{'+' if val > 0 else ''}{val} {key}")

    # Special badges from choices
    badge_map = {
        "guard_bird":  "Protector",
        "meditate":    "Temple Devotee",
        "act_royal":   "Royal Guest",
        "dig_treasure":"Cave Crawler",
    }
    if choice_id in badge_map:
        b = badge_map[choice_id]
        if b not in s.badges:
            s.badges.append(b)
            add_log(f"🏅 Badge earned: {BADGES.get(b,'')} {b}!")

    choice_text = next((c[0] for c in event["choices"] if c[1] == choice_id), choice_id)
    clean = choice_text.split("(")[0].strip()
    add_log(f"You chose: {clean} → {', '.join(msg_parts) if msg_parts else 'nothing happened'}")

    # Passive decay every turn
    s.hunger    = clamp(s.hunger    - 5)
    s.energy    = clamp(s.energy    - 3)
    s.happiness = clamp(s.happiness - 2)
    s.turn += 1

    # Random event (20% chance)
    if random.random() < 0.20:
        re_text, re_effects = random.choice(RANDOM_EVENTS)
        s.random_event_msg = re_text
        for k, v in re_effects.items():
            apply_effect(k, v)
    else:
        s.random_event_msg = None

    check_level()

    # Move to new location
    next_locs = [l for l in LOCATIONS if l["id"] != s.location["id"]]
    s.location = random.choice(next_locs)
    if s.location["id"] not in s.visited:
        s.visited.add(s.location["id"])
        s.locations_visited += 1
        loc_badge_map = {
            "market": "Market Pro",  "beach":  "Beach Lover",
            "forest": "Forest Walker","temple": "Temple Devotee",
            "city":   "City Slicker","cave":   "Cave Crawler",
            "palace": "Royal Guest",
        }
        b = loc_badge_map.get(s.location["id"])
        if b and b not in s.badges:
            s.badges.append(b)
            add_log(f"🏅 Badge: {BADGES.get(b,'')} {b}!")

    check_badges()

    # New event for the new location
    loc_events = EVENTS.get(s.location["id"], EVENTS["park"])
    s.event = random.choice(loc_events)

    # Check win / lose
    if s.health <= 0:
        s.game_over = True
    if s.xp >= 500 or s.locations_visited >= len(LOCATIONS):
        s.game_won = True

def prog_bar(val, color):
    st.markdown(f"""
    <div class="prog-bar-wrap">
      <div class="prog-bar-bg">
        <div class="prog-bar-fill" style="width:{val}%;background:{color}"></div>
      </div>
    </div>
    """, unsafe_allow_html=True)

# ─────────────────────────────────────────────
# RENDER
# ─────────────────────────────────────────────

st.markdown('<div class="game-title">🐾 Paw & Beyond</div>', unsafe_allow_html=True)
st.markdown('<div class="game-subtitle">A Dog\'s Grand Adventure Across India</div>', unsafe_allow_html=True)

s = st.session_state

# ── DOG SELECTION SCREEN ──
if not s.get("game_started", False):
    st.markdown("### 🐕 Choose Your Dog")
    dcols = st.columns(5)
    sel = s.get("selected_dog_idx", 0)

    for i, dog in enumerate(DOGS):
        with dcols[i]:
            cls = "selected" if sel == i else ""
            st.markdown(f"""
            <div class="dog-card {cls}">
              <div class="dog-emoji">{dog['emoji']}</div>
              <div class="dog-name">{dog['name']}</div>
              <div class="dog-desc">{dog['desc']}</div>
            </div>
            """, unsafe_allow_html=True)
            if st.button(f"Pick {dog['name'].split()[0]}", key=f"pick_{dog['id']}", use_container_width=True):
                st.session_state.selected_dog_idx = i
                st.rerun()

    sel = s.get("selected_dog_idx", 0)
    st.markdown(f"**Selected:** {DOGS[sel]['emoji']} {DOGS[sel]['name']} — {DOGS[sel]['desc']}")

    if st.button("🚀 Begin Adventure!", use_container_width=True):
        init_game(DOGS[sel])
        st.rerun()
    st.stop()

# ── GAME OVER ──
if s.get("game_over"):
    st.markdown(f"""
    <div class="gameover">
      <div style="font-size:72px">😢</div>
      <div style="font-family:'Fredoka One',cursive;font-size:36px;color:#991b1b">Game Over!</div>
      <div style="margin-top:12px;font-size:18px">
        {s.dog['emoji']} {s.dog['name']} collapsed after {s.turn} turns.<br>
        Final Score: <b>{s.xp} XP</b> | Level <b>{s.level}</b> | Coins: <b>{s.coins}</b>
      </div>
    </div>
    """, unsafe_allow_html=True)
    if st.button("🔄 Play Again", use_container_width=True):
        for k in list(st.session_state.keys()):
            del st.session_state[k]
        st.rerun()
    st.stop()

# ── GAME WON ──
if s.get("game_won"):
    st.markdown(f"""
    <div class="gamewin">
      <div style="font-size:72px">🏆</div>
      <div style="font-family:'Fredoka One',cursive;font-size:36px;color:#166534">You're a Legend!</div>
      <div style="margin-top:12px;font-size:18px">
        {s.dog['emoji']} {s.dog['name']} completed the Grand Adventure!<br>
        Final Score: <b>{s.xp} XP</b> | Level <b>{s.level}</b> | Coins: <b>{s.coins}</b>
        | Locations: <b>{s.locations_visited}/{len(LOCATIONS)}</b>
      </div>
      <div class="badge-wrap" style="justify-content:center;margin-top:16px">
        {''.join(f'<span class="badge">{BADGES.get(b,"🏅")} {b}</span>' for b in s.badges)}
      </div>
    </div>
    """, unsafe_allow_html=True)
    if st.button("🔄 Play Again", use_container_width=True):
        for k in list(st.session_state.keys()):
            del st.session_state[k]
        st.rerun()
    st.stop()

# ── MAIN GAME UI ──
left, right = st.columns([3, 2])

with left:
    # Stats pills
    st.markdown(f"""
    <div class="stats-wrap">
      <div class="stat-pill stat-health">❤️ Health: {s.health}</div>
      <div class="stat-pill stat-hunger">🍗 Hunger: {s.hunger}</div>
      <div class="stat-pill stat-energy">⚡ Energy: {s.energy}</div>
      <div class="stat-pill stat-happy">😊 Happy: {s.happiness}</div>
      <div class="stat-pill stat-coins">🪙 Coins: {s.coins}</div>
      <div class="stat-pill stat-xp">⭐ XP: {s.xp} (Lv{s.level})</div>
    </div>
    """, unsafe_allow_html=True)

    prog_bar(s.health,    "#ef4444")
    prog_bar(s.hunger,    "#f59e0b")
    prog_bar(s.energy,    "#3b82f6")
    prog_bar(s.happiness, "#22c55e")

    # Random event banner
    if s.get("random_event_msg"):
        st.markdown(
            f'<div class="event-box neutral">✨ Random Event! {s.random_event_msg}</div>',
            unsafe_allow_html=True
        )

    # Scene box
    loc = s.location
    event_text = s.event["text"] if s.event else "Looking around..."
    st.markdown(f"""
    <div class="scene-box">
      <span class="scene-emoji">{loc['emoji']}</span>
      <div class="scene-location">{loc['name']}</div>
      <div class="scene-text">{event_text}</div>
    </div>
    """, unsafe_allow_html=True)

    # Choice buttons
    if s.event:
        st.markdown("**What will you do?**")
        for choice_text, choice_id in s.event["choices"]:
            if st.button(choice_text, key=f"choice_{choice_id}_{s.turn}", use_container_width=True):
                handle_choice(choice_id, s.event)
                st.rerun()

    # Shop
    with st.expander("🛒 Shop (spend your coins)"):
        for item_name, cost in SHOP_ITEMS.items():
            item = ITEMS.get(item_name, {})
            sc1, sc2 = st.columns([3, 1])
            with sc1:
                st.markdown(
                    f"**{item.get('emoji','')} {item_name}** — {cost} coins "
                    f"| +{item.get('value',0)} {item.get('effect','?')}"
                )
            with sc2:
                if st.button("Buy", key=f"buy_{item_name}", use_container_width=True):
                    if s.coins >= cost:
                        s.coins -= cost
                        s.inventory.append(item_name)
                        add_log(f"🛒 Bought {item_name} for {cost} coins!")
                    else:
                        add_log("❌ Not enough coins!")
                    st.rerun()

    # Inventory / use items
    if s.inventory:
        with st.expander(f"🎒 Inventory ({len(s.inventory)} items)"):
            for item_name in list(set(s.inventory)):
                count = s.inventory.count(item_name)
                item  = ITEMS.get(item_name, {})
                ic1, ic2 = st.columns([3, 1])
                with ic1:
                    st.write(f"{item.get('emoji','')} {item_name} x{count}")
                with ic2:
                    if st.button("Use", key=f"use_{item_name}", use_container_width=True):
                        if item.get("effect") == "all":
                            for k in ["health","hunger","energy","happiness"]:
                                apply_effect(k, item.get("value", 10))
                        else:
                            apply_effect(item.get("effect","happiness"), item.get("value", 10))
                        s.inventory.remove(item_name)
                        add_log(f"Used {item_name}!")
                        st.rerun()

with right:
    # Dog info card
    st.markdown(f"""
    <div style="background:white;border:3px solid #f59e0b;border-radius:18px;
                padding:20px;text-align:center;margin-bottom:14px">
      <div style="font-size:56px">{s.dog['emoji']}</div>
      <div style="font-family:'Fredoka One',cursive;font-size:20px;color:#8b5e3c">
        {s.dog['name']}
      </div>
      <div style="font-size:12px;color:#6b7280;margin-top:4px">
        Turn {s.turn} • Level {s.level} • {s.locations_visited} locations
      </div>
      <div style="margin-top:10px;font-size:12px;font-weight:700;color:#059669">
        Bonus: +1 {s.dog['bonus'].upper()}
      </div>
    </div>
    """, unsafe_allow_html=True)

    # Badges
    st.markdown('<div class="inv-title">🏅 Badges</div>', unsafe_allow_html=True)
    badges_html = "".join(
        f'<span class="badge">{BADGES.get(b,"🏅")} {b}</span>' for b in s.badges
    )
    st.markdown(f'<div class="badge-wrap">{badges_html}</div>', unsafe_allow_html=True)

    # World map
    st.markdown('<div style="height:12px"></div>', unsafe_allow_html=True)
    st.markdown('<div class="inv-title">🗺️ Locations Visited</div>', unsafe_allow_html=True)
    for loc in LOCATIONS:
        visited = loc["id"] in s.visited
        current = loc["id"] == s.location["id"]
        style   = "color:#22c55e;font-weight:800" if current else ("color:#6b7280" if visited else "color:#d1d5db")
        icon    = "📍" if current else ("✅" if visited else "⬜")
        st.markdown(
            f'<div style="font-size:13px;{style};padding:2px 0">'
            f'{icon} {loc["emoji"]} {loc["name"]}</div>',
            unsafe_allow_html=True
        )

    # Adventure log
    st.markdown('<div style="height:12px"></div>', unsafe_allow_html=True)
    st.markdown('<div class="inv-title">📜 Adventure Log</div>', unsafe_allow_html=True)
    log_html = "<br>".join(s.log[:10])
    st.markdown(f'<div class="log-box">{log_html}</div>', unsafe_allow_html=True)

    # Quick actions
    st.markdown('<div style="height:8px"></div>', unsafe_allow_html=True)
    qa1, qa2 = st.columns(2)
    with qa1:
        if st.button("😴 Rest (+20E)", use_container_width=True):
            s.energy = clamp(s.energy + 20)
            s.hunger = clamp(s.hunger - 8)
            s.turn  += 1
            add_log("😴 You rested and recovered energy.")
            s.event = random.choice(EVENTS.get(s.location["id"], EVENTS["park"]))
            s.random_event_msg = None
            if s.health <= 0:
                s.game_over = True
            st.rerun()
    with qa2:
        if st.button("🔀 Explore new area", use_container_width=True):
            next_locs  = [l for l in LOCATIONS if l["id"] != s.location["id"]]
            s.location = random.choice(next_locs)
            if s.location["id"] not in s.visited:
                s.visited.add(s.location["id"])
                s.locations_visited += 1
            s.event    = random.choice(EVENTS.get(s.location["id"], EVENTS["park"]))
            s.energy   = clamp(s.energy - 10)
            s.turn    += 1
            s.random_event_msg = None
            add_log(f"🗺️ Moved to {s.location['name']}")
            check_badges()
            if s.health <= 0:
                s.game_over = True
            if s.locations_visited >= len(LOCATIONS):
                s.game_won = True
            st.rerun()