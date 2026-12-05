import os
import re
import random
from difflib import get_close_matches

class Monster:
    def __init__(self, attributes):
        self.attributes = attributes

    def update_attribute(self, key, new_value):
        if key in self.attributes:
            self.attributes[key] = new_value

    def __str__(self):
        monster_str = []
        for key, value in self.attributes.items():
            if isinstance(value, list):
                for v in value:
                    monster_str.append(f"{key}:{v}")
            else:
                monster_str.append(f"{key}:{value}")
        return "\n".join(monster_str) + "\n"

class MonsterFileEditor:
    def __init__(self, gamedata_path):
        self.gamedata_path = gamedata_path
        self.monster_file = os.path.join(gamedata_path, "monster.txt")
        self.monsters = []
        self.categories = {}

        # Define valid sets for attributes
        self.valid_flags = set()
        self.valid_spells = set()
        self.valid_item_types = set()
        self.valid_drop_bases = set()
        self.valid_mimic_types = set()
        self.valid_friend_types = set()
        self.valid_friend_bases = set()
        self.valid_blow_methods = set() 
        self.valid_blow_effects = set()  

        self.load_monsters()
        self.extract_valid_values()
        self.load_blow_data()  


    def extract_valid_values(self):
        """Extracts valid values from existing monster attributes."""
        for monster in self.monsters:
            if "flags" in monster.attributes:
                flags = monster.attributes["flags"]
                if isinstance(flags, list):
                    for flag in flags:
                        self.valid_flags.update(flag.strip().upper().split("|"))
                else:
                    self.valid_flags.update(flags.strip().upper().split("|"))

            if "spells" in monster.attributes:
                spells = monster.attributes["spells"]
                if isinstance(spells, list):
                    for spell in spells:
                        self.valid_spells.update(spell.strip().upper().split("|"))
                else:
                    self.valid_spells.update(spells.strip().upper().split("|"))

            if "drop" in monster.attributes:
                drops = monster.attributes["drop"]
                if isinstance(drops, list):
                    for drop in drops:
                        self.valid_item_types.update(drop.strip().upper().split("|"))
                else:
                    self.valid_item_types.update(drops.strip().upper().split("|"))

            if "drop-base" in monster.attributes:
                drop_bases = monster.attributes["drop-base"]
                if isinstance(drop_bases, list):
                    for base in drop_bases:
                        self.valid_drop_bases.update(base.strip().upper().split("|"))
                else:
                    self.valid_drop_bases.update(drop_bases.strip().upper().split("|"))

            if "mimic" in monster.attributes:
                mimics = monster.attributes["mimic"]
                if isinstance(mimics, list):
                    for mimic in mimics:
                        self.valid_mimic_types.update(mimic.strip().upper().split("|"))
                else:
                    self.valid_mimic_types.update(mimics.strip().upper().split("|"))

            if "friends" in monster.attributes:
                friends = monster.attributes["friends"]
                if isinstance(friends, list):
                    for friend in friends:
                        self.valid_friend_types.update(friend.strip().upper().split("|"))
                else:
                    self.valid_friend_types.update(friends.strip().upper().split("|"))

            if "friends-base" in monster.attributes:
                friend_bases = monster.attributes["friends-base"]
                if isinstance(friend_bases, list):
                    for base in friend_bases:
                        self.valid_friend_bases.update(base.strip().upper().split("|"))
                else:
                    self.valid_friend_bases.update(friend_bases.strip().upper().split("|"))


    def display_categories(self):
        """Displays all available monster categories."""
        if not self.categories:
            print("No categories found.")
            return
        print("Available Categories:")
        for category in self.categories.keys():
            print(f" - {category}")

    def load_blow_data(self):
        if os.path.exists(self.blow_methods_file):
            with open(self.blow_methods_file, "r") as f:
                for line in f:
                    if line.startswith("name:"):
                        self.valid_blow_methods.add(line.split(":")[1].strip().upper())
        if os.path.exists(self.blow_effects_file):
            with open(self.blow_effects_file, "r") as f:
                for line in f:
                    if line.startswith("name:"):
                        self.valid_blow_effects.add(line.split(":")[1].strip().upper())

    def load_blow_data(self):
        """Loads valid blow methods and effects from external data files."""
        self.valid_blow_methods.clear()  # Ensure sets are cleared before loading
        self.valid_blow_effects.clear()

        # Read blow methods
        blow_methods_file = os.path.join(self.gamedata_path, "blow_methods.txt")
        if os.path.exists(blow_methods_file):
            with open(blow_methods_file, "r") as f:
                for line in f:
                    if line.startswith("name:"):
                        method = line.split(":")[1].strip().upper()
                        self.valid_blow_methods.add(method)

        # Read blow effects
        blow_effects_file = os.path.join(self.gamedata_path, "blow_effects.txt")
        if os.path.exists(blow_effects_file):
            with open(blow_effects_file, "r") as f:
                for line in f:
                    if line.startswith("name:"):
                        effect = line.split(":")[1].strip().upper()
                        self.valid_blow_effects.add(effect)


    def load_monsters(self):
        if not os.path.exists(self.monster_file):
            print("Error: Monster file not found.")
            return

        with open(self.monster_file, "r") as f:
            lines = f.readlines()
            monster_data = {}
            for line in lines:
                line = line.strip()
                if line.startswith("name:"):
                    if "name" in monster_data:
                        self.monsters.append(Monster(monster_data))
                        base = monster_data.get("base", "Unknown")
                        if base not in self.categories:
                            self.categories[base] = []
                        self.categories[base].append(monster_data["name"])
                    monster_data = {"name": line.split(":")[1].strip()}
                elif ":" in line:
                    key, value = line.split(":", 1)
                    key, value = key.strip(), value.strip()
                    if key in monster_data:
                        if isinstance(monster_data[key], list):
                            monster_data[key].append(value)
                        else:
                            monster_data[key] = [monster_data[key], value]
                    else:
                        monster_data[key] = value
            if "name" in monster_data:
                self.monsters.append(Monster(monster_data))

    def search_monster(self, query):
        names = [m.attributes.get("name", "") for m in self.monsters if "name" in m.attributes]
        matches = get_close_matches(query, names, n=5, cutoff=0.4)
        return matches if matches else ["No close matches found."]

    def display_monsters_by_category(self, category):
        """Displays monsters belonging to a selected category."""
        if category in self.categories:
            print(f"Monsters in category '{category}':")
            for monster in self.categories[category]:
                print(f" - {monster}")
        else:
            print("Invalid category.")

    import random

    def edit_monster(self, monster_name):
        monster = next((m for m in self.monsters if m.attributes.get("name") == monster_name), None)
        if not monster:
            print("Monster not found.")
            return

        print(f"Editing {monster_name}")
        print("Current Attributes:")
        for key, value in monster.attributes.items():
            print(f"  {key}: {value}")

        list_attributes = {"flags", "spells", "drop", "drop-base", "mimic", "friends", "friends-base"}

        while True:
            attribute_to_edit = input("Enter attribute to change (or 'done' to finish): ").strip().lower()
            if attribute_to_edit == "done":
                break

            if attribute_to_edit == "blow":
                if not self.valid_blow_methods or not self.valid_blow_effects:
                    print("⚠ No valid blow methods or effects found. Ensure blow data is loaded.")
                    continue

                # Show valid blow methods
                method_suggestions = random.sample(list(self.valid_blow_methods), min(10, len(self.valid_blow_methods)))
                effect_suggestions = random.sample(list(self.valid_blow_effects), min(10, len(self.valid_blow_effects)))

                print("\n💡 Suggested blow methods:")
                print(" | ".join(method_suggestions))
                print("\n💡 Suggested blow effects:")
                print(" | ".join(effect_suggestions))

                print("Example format: PUNCH:STUN:5d8")
                new_value = input("Enter new blow values (method:effect:damage): ").strip().upper()

                # Validate format
                parts = new_value.split(":")
                if len(parts) != 3:
                    print("❌ Invalid format. Expected: METHOD:EFFECT:DAMAGE")
                    continue

                method, effect, damage = parts[0].strip(), parts[1].strip(), parts[2].strip()

                # Validate method and effect
                invalid_items = []
                if method not in self.valid_blow_methods:
                    invalid_items.append(f"Invalid method: {method}")
                if effect not in self.valid_blow_effects:
                    invalid_items.append(f"Invalid effect: {effect}")

                if invalid_items:
                    print("❌ " + " | ".join(invalid_items))
                    continue

                # Update blow attribute
                monster.update_attribute(attribute_to_edit, new_value)
                print(f"✅ {attribute_to_edit} updated to: {new_value}\n")

            elif attribute_to_edit in list_attributes:
                # Get the valid options for the selected list attribute
                if attribute_to_edit == "flags":
                    valid_options = list(self.valid_flags)
                elif attribute_to_edit == "spells":
                    valid_options = list(self.valid_spells)
                elif attribute_to_edit == "drop":
                    valid_options = list(self.valid_item_types)
                elif attribute_to_edit == "drop-base":
                    valid_options = list(self.valid_drop_bases)
                elif attribute_to_edit == "mimic":
                    valid_options = list(self.valid_mimic_types)
                elif attribute_to_edit == "friends":
                    valid_options = list(self.valid_friend_types)
                elif attribute_to_edit == "friends-base":
                    valid_options = list(self.valid_friend_bases)
                else:
                    valid_options = []

                if not valid_options:
                    print(f"⚠ No valid options available for {attribute_to_edit}. Skipping.")
                    continue

                # Show 10 random suggestions
                suggestions = random.sample(valid_options, min(10, len(valid_options)))
                print(f"\n💡 Suggested {attribute_to_edit} values:")
                print(" | ".join(suggestions))

                print(f"Example format: {suggestions[0]}|{suggestions[1]}")
                new_value = input(f"Enter new {attribute_to_edit} values, separated by '|': ").strip().upper()

                # Convert to list and validate
                new_value_list = [v.strip() for v in new_value.split("|")]
                invalid_values = [v for v in new_value_list if v not in valid_options]

                if invalid_values:
                    print(f"❌ Invalid {attribute_to_edit}: {', '.join(invalid_values)}. Please try again.")
                    continue  # Ask the user again without updating

                # Update attribute with valid values
                monster.update_attribute(attribute_to_edit, new_value_list)
                print(f"✅ {attribute_to_edit} updated to: {new_value_list}\n")

            elif attribute_to_edit in monster.attributes:
                new_value = input(f"Enter new value for {attribute_to_edit} ({monster.attributes[attribute_to_edit]}): ")
                monster.update_attribute(attribute_to_edit, new_value)
                print(f"✅ {attribute_to_edit} updated successfully!\n")
            else:
                print("❌ Invalid attribute name.")

    def save_monsters(self):
        """Saves the updated monster list to a new file."""
        new_file_name = input("Enter filename to save changes (default: monster_updated.txt): ").strip()
        if not new_file_name:
            new_file_name = "monster_updated.txt"  # Default filename
        
        new_file_path = os.path.join(self.gamedata_path, new_file_name)
        
        with open(new_file_path, "w") as f:
            for monster in self.monsters:
                f.write(str(monster) + "\n")
        
        print(f"✅ Monsters saved to {new_file_path}")


import os
import argparse

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Monster File Editor for Angband")
    parser.add_argument("gamedata_path", help="Path to the gamedata directory")
    args = parser.parse_args()

    if not os.path.isdir(args.gamedata_path):
        print(f"❌ Error: The provided gamedata path '{args.gamedata_path}' does not exist.")
        exit(1)

    mfe = MonsterFileEditor(args.gamedata_path)

    while True:
        action = input("Do you want to search by category or name? (category/name/save/exit): ").strip().lower()

        if action == "exit":
            print("Exiting without saving.")
            break

        elif action == "category":
            mfe.display_categories()
            category = input("Select category name: ").strip()
            mfe.display_monsters_by_category(category)
            monster_name = input("Enter monster name to edit: ").strip()
            mfe.edit_monster(monster_name)

        elif action == "name":
            monster_name = input("Enter monster name to edit: ").strip()
            mfe.edit_monster(monster_name)

        elif action == "save":
            mfe.save_monsters()

        else:
            print("❌ Invalid option. Please enter 'category', 'name', 'save', or 'exit'.")
