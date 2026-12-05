# Monster File Editor (MFE)

## Overview

The **Monster File Editor (MFE)** is a command-line utility designed for modifying monster attributes in the **Angband** game. It allows players to customize various monster properties such as **speed, hit points, attacks, flags, and more**. The program loads monster data from the game’s **gamedata directory** and provides an interactive way to edit and save changes.

After editing, MFE saves the modified monsters to a **new file**, which can be used to replace the original monster file in the Angband game.

---

## **Installation**

### **Prerequisites**
- **Python 3.x** (Required to run the program)
- **Access to Angband game files** (Specifically the `gamedata` directory)
- **Write permissions** for the `gamedata` directory (to save changes)

---

## **Usage**

### **Running the Program**
To run the **Monster File Editor**, open a terminal and execute:

```sh
python3 mfe.py /path/to/gamedata
```

### **How It Works**
- The program **loads monster data** from `monster.txt` and related files.
- Users can **search for monsters** by category or name.
- Users can **edit monster attributes interactively**.
- Changes can be **saved to a new file** to prevent accidental overwrites.

---

### **Example Run**
```sh
$ python3 mfe.py /Users/player/Angband/gamedata
```
```
Do you want to search by category or name? (category/name/save/exit): category
Available Categories:
- player
- townsfolk
- feline
- canine
- humanoid
[...and many more...]
Select category name: canine

Monsters in category 'canine':
- scruffy little dog
- wild dog
- Grip, Farmer Maggot's Dog
- Fang, Farmer Maggot's Dog
- wolf
- white wolf
[...and more canine monsters...]

Enter monster name to edit: wild dog

Editing wild dog
Current Attributes:
  name: wild dog
  base: canine
  speed: 110
  hit-points: 3
  armor-class: 3
  blow: BITE:HURT:1d1
  flags: GROUP_AI
  friends: 100:2d7:Same
  desc: It is a yapping snarling dog, dangerous when in a pack.

Enter the attribute you want to change (or type 'done' to finish): speed
Enter new value for speed (110): 120
✅ speed updated successfully!

Enter attribute to change (or 'done' to finish): done

Do you want to search by category or name? (category/name/save/exit): save
Enter filename to save changes (default: monster_updated.txt): my_custom_monsters.txt

✅ Monsters saved to /Users/player/Angband/gamedata/my_custom_monsters.txt
```

---

## **Key Features**
### **1️⃣ Monster Selection**
- **Browse monsters by category** or **search directly by name**.
- **Categories are loaded dynamically** from the game files.

### **2️⃣ Attribute Editing**
Users can modify multiple monster attributes, including:
- **Name**
- **Speed**
- **Hit points**
- **Experience**
- **Blows (attacks)**
- **Flags**
- **Description**
- **Friends & allies**
- **Drops and rewards**
- **many more...**

### **3️⃣ Data Validation**
- Ensures **only valid flags, spells, attack methods, drops, etc** can be assigned. Else, it throws an error
- **Validates blow attributes** (attack methods and effects) using `blow_methods.txt` and `blow_effects.txt`.
- Prevents **incorrect values from being saved**.

### **4️⃣ Multiple Monster Editing**
- Users can **edit multiple monsters in a single session**.
- The program remains active until the user chooses to **exit**.

### **5️⃣ Custom Save Location**
- Users can specify a **custom filename** when saving changes.
- The default filename is **`monster_updated.txt`**.
- The modified file can be **manually copied to replace the original `monster.txt`**.

---

## **After Editing**
After making changes:
1. Locate the saved file in the **gamedata directory** (e.g., `monster_updated.txt`).
2. **Backup your original `monster.txt` file** (to prevent data loss).
3. **Replace `monster.txt` with your modified file**.
4. Restart **Angband** to see the new monster changes in effect.

---

## **File Structure**
| File                | Description |
|---------------------|-------------|
| `mfe.py`           | Main program file |
| `test_mfe.py`      | Main testing file |
| `mfeman.txt`       | Man page documentation |
| `MANUAL_TEST_CASES_RAN_INSTRUCTIONS.txt` | Instructions for running tests |
| `Instructions To Run Testing File`       | Instructions for test_mfe.py |
| `TIME_ACCOUNTING.txt` | Document detailing time spent on development |

---

## **Troubleshooting**
### **1️⃣ Error: "The provided gamedata path does not exist"**
🔹 Ensure you are entering the **correct path to Angband’s `gamedata` directory**.

🔹 Example:
```sh
python mfe.py /Users/player/Angband/gamedata
```

### **2️⃣ Error: "Invalid attribute name"**
🔹 Make sure you enter **an existing attribute name**.  
🔹 If editing **flags, spells, or blows**, use the **suggested valid values**.

### **3️⃣ How do I undo changes?**
🔹 If something goes wrong, **restore your backup** of `monster.txt`.  
🔹 You can also re-run MFE and **edit the monster again**.

---

## **Future Enhancements**
🔹 **Improve data export/import formats**  
🔹 **Add batch editing capabilities**  
🔹 **Support for additional monster attributes**  

---

## **Contributors**
- **Developer:** Mitanshu, Vismith, Akash, Susan, Owen  
- **Game Integration:** Adapted for **Angband gamedata structure**  
- **Testing & Debugging:** Validated against **monster.txt** and external data files**  
