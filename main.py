import json
stats = {}

ENDING_NAMES = {
    "early_ending": "Early ending: No pretending",
    "ending1": "Ending 1: Light and shadow",
    "ending2": "Ending 2: Two steps away",
    "ending3": "Ending 3: A moment of bliss",
    "ending4": "Ending 4: A dreamer still",
    "ending5": "Ending 5: The white nights",
}

unlocked = set()

#italics    
ITALIC = "\033[3m"
RESET = "\033[0m"

#read fromjson 
def load_story(path):
    with open(path, "r") as file:
        return json.load(file)

def show_title():
    print()
    print("=============================")
    print("   -----WHITE NIGHTS-----")
    print()
    print("  after Dostoevsky's story")
    print("=============================")
    print()

def show_rules():
    print()
    print("-----HOW TO PLAY-----")
    print("- Press enter to read the next line and continue.")
    print("- When you see numbered choices, type the number corresponding to the choice you wish to pick.")
    print("- Your choices affect who you are in the story and decide the ending.")
    print()
    input("Press enter to go back to the main menu.")


def main_menu(story):
    menu = [
        {"label": "1. Start the game", "action": "start"},
        {"label": "2. How to play", "action": "rules"},
        {"label": "3. Quit", "action": "quit"},
    ]
    while True:
        show_title()
        choice = ask(menu)
        if choice["action"] == "start":
            stats.clear()
            ending = play(story)
            unlocked.add(ending)
            show_summary(ending)
        elif choice["action"] == "rules":
            show_rules()

def show(lines):
    for line in lines:
        for part in line["text"].split("\n"):
            if line.get("style") == "letter":
                print(ITALIC + part + RESET)
            else:
                print(part)
            input()

def ask(choices):
    for choice in choices:
        print(choice["label"])
    while True:
        answer = input("> ")
        if answer.isdigit() and 1 <= int(answer) <= len(choices):
            return choices[int(answer) - 1]
        print(f"Please type a number from 1 to {len(choices)}.")

def apply_traits(traits):
    for name, amount in traits.items():
        stats[name] = stats.get(name, 0) + amount


def value_of(x):
    if isinstance(x, str):
        return stats.get(x, 0)
    return x

#check if condition is true
def condition_true(cond):
    left = value_of(cond["check"])
    right = value_of(cond["with"])
    sign = cond["is"]
    if sign == ">":
        return left > right
    elif sign == ">=":
        return left >= right
    elif sign == "<":
        return left < right
    elif sign == "<=":
        return left <= right
    elif sign == "==":
        return left == right
    
def pick_next(rules):
    for rule in rules:
        conditions = rule.get("all", [])
        if all(condition_true(cond) for cond in conditions):
            return rule["next"]
        
def play(story):
    scene = "intro"  
    last = scene    
    while scene is not None:
        last = scene
        show(story[scene])
        if scene + "_choices" in story:
            choice = ask(story[scene + "_choices"])
            show(choice["result"])
            apply_traits(choice["traits"]) 
            scene = choice["next"]
        elif scene + "_switch" in story:           
            scene = pick_next(story[scene + "_switch"])
        else:
            scene = story.get(scene + "_next")
    return last      

#after every ending a summary of player's stats
def show_summary(ending):
    print("------------------------------")
    print("THE END")
    print()
    print(ENDING_NAMES.get(ending, ending))
    print(f"Endings unlocked: {len(unlocked)}/{len(ENDING_NAMES)}")
    print()
    print("Your stats:")
    print(f"{'Honest':<10}{stats.get('honest', 0)}")
    print(f"{'Masks':<10}{stats.get('masks', 0)}")
    print(f"{'Closeness':<10}{stats.get('close', 0)}")
    print("------------------------------")

main_menu(load_story("story.json"))