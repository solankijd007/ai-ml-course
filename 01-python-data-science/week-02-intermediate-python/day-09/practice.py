"""Day 09 — Modules, Packages, venv, and pip: Concept Practice.

Type each section manually in VS Code and run:
    python practice.py
"""

import math
import random
import datetime as dt
import pathlib as p
from ai_utils import clean_prompt, count_words, estimate_token_cost

# 1. Built-in `math` and `random` modules
# TODO: Import math and random. Print math.sqrt(144), math.ceil(4.3),
# and a random choice from ["gpt-4o-mini", "gemini-flash", "claude-sonnet"]

print(math.sqrt(144))  # Output: 12.0
print(math.ceil(4.3))  # Output: 5
print(random.choice(["gpt-4o-mini", "gemini-flash", "claude-sonnet"])) 

# 2. `datetime` module (with alias `import datetime as dt`)
# TODO: Print today's date and current year
print(dt.date.today())
print(dt.date.today().year)

# 3. `pathlib` module
# TODO: Print current working directory (Path.cwd()) and this file's parent folder (Path(__file__).parent)
print(p.Path.cwd())
print(p.Path(__file__).parent)  


# 4. Importing from your own custom package (`ai_utils`)
# TODO: Import clean_prompt, count_words, estimate_token_cost from ai_utils and test them
print(clean_prompt("   Hello, AI!   "))
print(count_words("Hello, AI!"))
print(f"${estimate_token_cost(count_words('Hello, AI!')):.6f}")



# 5. Checking __name__
# TODO: Print __name__ and check if __name__ == "__main__"
print(__name__)
if __name__ == "__main__":
    print("This script is being run directly.")
