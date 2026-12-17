# Day 09 — Modules, Packages, Virtual Environments (`venv`), and `pip`

- **Date:** 2026-12-17
- **Phase:** Month 1 — Week 2: Intermediate Python
- **Daily Target:** 4 Hours (`30%` Theory + `70%` Practical)

---

## 🎯 Today's Learning Objectives
1. Built-in modules (`math`, `random`, `datetime`, `os`, `pathlib`)
2. Creating & importing your own **Module** (`.py` file) and **Package** (folder with `__init__.py`)
3. Understanding `if __name__ == "__main__":` (why Python scripts use it)
4. Virtual Environments (`python3 -m venv .venv`), `pip install`, `pip list`, `pip freeze > requirements.txt`
5. **Mini Project 09:** Modular AI Utility Package (`ai_utils/` + `day09.py`)

---

## 📘 Complete Concept Guide (Hindi + English Terms)

### 1. Module vs Package (JS/Node.js Comparison)
| Concept | Node.js / TypeScript | Python |
| :--- | :--- | :--- |
| Module | `utils.js` + `import/export` | `utils.py` + `import utils` |
| Package | Folder with `index.js` | Folder with `__init__.py` |
| Dependencies file | `package.json` | `requirements.txt` (or `pyproject.toml`) |
| Isolated dependencies | `node_modules/` | `.venv/` (Virtual Environment) |

**Import styles in Python:**
```python
import math
print(math.sqrt(25))              # 5.0

from math import sqrt, ceil       # specific functions import
print(ceil(4.2))                  # 5

import datetime as dt             # alias (jaise import numpy as np, import pandas as pd!)
print(dt.date.today())
```

---

### 2. Custom Module & Package
- **Module:** Koi bhi `.py` file (e.g., `math_helpers.py`) jise doosri file `import math_helpers` karke use kare.
- **Package:** Ek folder (e.g., `ai_utils/`) jisme `__init__.py` file aur multiple modules (`text_tools.py`, `cost_tools.py`) hote hain:
```python
from ai_utils.text_tools import clean_prompt, count_words
from ai_utils.cost_tools import estimate_token_cost
```

---

### 3. `if __name__ == "__main__":` kya karta hai?
- Jab aap kisi file ko **directly run** karte hain (`python my_file.py`), tab Python `__name__` ki value `"__main__"` set karta hai.
- Jab kisi doosre script se use **import** karte hain (`import my_file`), tab `__name__` ki value `"my_file"` hoti hai — isliye `if __name__ == "__main__":` ke andar ka test code import karte waqt **nahi chalta**!

---

### 4. `venv`, `pip`, aur `requirements.txt`
Har Python project ka apna alag `.venv` hona chahiye taaki different projects ke package versions conflict na karein:
```bash
python3 -m venv .venv                 # Create virtual environment
source .venv/bin/activate             # Activate on Linux/Mac
pip install requests                  # Install package inside .venv
pip list                              # Check installed packages
pip freeze > requirements.txt         # Save exact package versions
pip install -r requirements.txt       # Install all packages on another machine/server
```

---

## 📁 Files in This Folder
1. [`ai_utils/`](./ai_utils/text_tools.py) — Example custom package (`text_tools.py`, `cost_tools.py`)
2. [`practice.py`](./practice.py) — Built-in modules (`math`, `random`, `datetime`, `pathlib`) & custom imports practice
3. [`day09.py`](./day09.py) — Mini Project 09: Modular AI Utility App importing from `ai_utils`
4. [`exercises.py`](./exercises.py) — 5 Exercises (Modules, Packages, `__name__`, CLI/pip workflow)
5. [`quiz.md`](./quiz.md) — Day 09 Progress Test (8 Questions)
6. [`notes.md`](./notes.md) — Aaj ke revision notes likhein
