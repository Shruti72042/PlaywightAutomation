
import csv

def load_locators(file_path="data/locators/LoginPageLocators.csv"):
    """
    Reads a 2-column CSV file (no headers) and returns a dict
    Example: {"username_input": "#username", "password_input": "#password"}
    """
    with open(file_path, mode="r", encoding="utf-8") as file:
        reader = csv.reader(file)
        locators = {rows[0].strip(): rows[1].strip() for rows in reader}
    return locators

# Global variable to load once and reuse
LOCATORS = load_locators()

def get_locator(key):
    """Fetch locator directly by key from preloaded dictionary."""
    return LOCATORS.get(key, f"[Missing locator: {key}]")
