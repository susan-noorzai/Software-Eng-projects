import unittest
from unittest.mock import patch
import os
import io
from mfe import MonsterFileEditor, Monster  # Import your script

class TestMonsterFileEditor(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        """Set up a temporary game data directory for testing"""
        cls.test_dir = "/tmp/test_gamedata"
        os.makedirs(cls.test_dir, exist_ok=True)

        # Create a mock monster file
        cls.test_monster_file = os.path.join(cls.test_dir, "monster.txt")
        with open(cls.test_monster_file, "w") as f:
            f.write("name:Scruffy Little Dog\nbase:canine\nspeed:110\n")
            f.write("name:Scrawny Cat\nbase:feline\nspeed:100\n")

        # Initialize MonsterFileEditor with test directory
        cls.mfe = MonsterFileEditor(cls.test_dir)

    def test_search_monster_valid(self):
        """Test searching for an existing monster"""
        result = self.mfe.search_monster("Scruffy Little Dog")
        self.assertIn("Scruffy Little Dog", result)

    def test_search_monster_fuzzy_match(self):
        """Test searching for a monster with a partial name"""
        result = self.mfe.search_monster("Scruffy")
        self.assertTrue(any("Scruffy Little Dog" in match for match in result))

    def test_search_monster_invalid(self):
        """Test searching for a non-existent monster"""
        result = self.mfe.search_monster("Unknown Monster")
        self.assertEqual(result, ["No close matches found."])

    def test_edit_speed_attribute(self):
        """Test editing the speed attribute of a monster"""
        monster = next(m for m in self.mfe.monsters if m.attributes["name"] == "Scruffy Little Dog")
        monster.update_attribute("speed", "120")
        self.assertEqual(monster.attributes["speed"], "120")

    def test_edit_invalid_attribute(self):
        """Test trying to edit an invalid attribute"""
        monster = next(m for m in self.mfe.monsters if m.attributes["name"] == "Scruffy Little Dog")
        monster.update_attribute("magic-power", "999")
        self.assertNotIn("magic-power", monster.attributes)

    def test_save_monsters_with_different_filename(self):
        """Test saving monster data with a custom filename"""
        test_save_file = os.path.join(self.test_dir, "custom_monster_file.txt")
        with patch("builtins.input", return_value="custom_monster_file.txt"):
            self.mfe.save_monsters()

        # Check if the file was created
        self.assertTrue(os.path.exists(test_save_file))

        # Verify contents
        with open(test_save_file, "r") as f:
            contents = f.read()
        self.assertIn("Scruffy Little Dog", contents)

    @classmethod
    def tearDownClass(cls):
        """Clean up after tests"""
        if os.path.exists(cls.test_dir):
            for file in os.listdir(cls.test_dir):
                os.remove(os.path.join(cls.test_dir, file))
            os.rmdir(cls.test_dir)

if __name__ == "__main__":
    unittest.main()
