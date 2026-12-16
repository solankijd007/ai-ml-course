# Day 08 — OOP: Classes, Objects, and Inheritance

- **Date:** 2026-12-16
- **Phase:** Month 1 — Week 2: Intermediate Python
- **Daily Target:** 4 Hours (`30%` Theory + `70%` Practical)

---

## 🎯 Today's Learning Objectives
1. What is OOP (`class` and `object`) & why AI frameworks use it (`PyTorch nn.Module`, `Pydantic BaseModel`, `LangChain BaseTool`)
2. `__init__` constructor and `self` (vs JS/TS `constructor` and `this`)
3. Instance attributes vs Class attributes
4. Methods and `__str__()`
5. **Inheritance** (`class Child(Parent):`), `super().__init__()`, and Method Overriding
6. **Mini Project 08:** LLM Provider Registry (`day08.py`)

---

## 📘 Complete Concept Guide (Hindi + English Terms)

### 1. Class, Object, `__init__`, aur `self`
- **Class:** Blueprint/Template (jaise `class Student:`).
- **Object (Instance):** Us blueprint se bana actual data (jaise `s1 = Student("Jagdish", 88)`).
- **`__init__`:** Constructor method jo object bante hi automatically chalta hai.
- **`self`:** Current object ka reference (JavaScript ke `this` jaisa, par Python me har method ke 1st parameter me likhna compulsory hai).

```python
class AIModel:
    framework = "PyTorch"   # Class attribute (sabhi objects me shared)

    def __init__(self, name: str, accuracy: float):
        self.name = name            # Instance attribute (har object ka apna)
        self.accuracy = accuracy

    def summary(self) -> str:
        return f"{self.name} ({self.framework}) -> Acc: {self.accuracy:.2%}"

    def __str__(self) -> str:
        return self.summary()

m1 = AIModel("ChurnClassifier", 0.89)
print(m1)   # __str__ automatically call hota hai!
```

---

### 2. Inheritance & `super()` (Code Reuse!)
Jab ek nayi class kisi existing class ki properties aur methods inherit karti hai:
- **Parent / Base Class:** Common properties aur methods rakhti hai.
- **Child / Subclass:** `class OpenAIClient(BaseLLM):` — parent se sab kuch leti hai aur naya behaviour add/override karti hai.

```python
class BaseLLM:
    def __init__(self, model_name: str):
        self.model_name = model_name

    def generate(self, prompt: str) -> str:
        return f"[{self.model_name}] Response to: {prompt}"


class GeminiClient(BaseLLM):
    def __init__(self, model_name: str, api_version: str = "v1"):
        super().__init__(model_name)     # Parent ka __init__ call karta hai
        self.api_version = api_version

    # Method Overriding (Parent ke method ko customize karna)
    def generate(self, prompt: str) -> str:
        return f"[Gemini {self.api_version} - {self.model_name}] Answering: {prompt}"


bot = GeminiClient("gemini-2.5-flash")
print(bot.generate("What is RAG?"))
```

> **AI/ML Connection:** Jab aap Month 3 me PyTorch seekhenge, tab har neural network aise likha jayega:  
> `class MyNet(nn.Module):` + `super().__init__()`!

---

## 📁 Files in This Folder
1. [`practice.py`](./practice.py) — Classes, `__init__`, `self`, `__str__`, aur Inheritance practice
2. [`day08.py`](./day08.py) — Mini Project 08: Multi-Provider LLM Client Simulator
3. [`exercises.py`](./exercises.py) — 5 OOP Exercises
4. [`quiz.md`](./quiz.md) — Day 08 Progress Test (8 Questions)
5. [`notes.md`](./notes.md) — Aaj ke revision notes likhein
