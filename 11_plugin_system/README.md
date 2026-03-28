# Problem 11: Plugin System with Dynamic Loading

**Tier:** 4 — Expert
**Skills:** `importlib`, `pkgutil`, abstract base classes, `__init_subclass__`, dynamic dispatch

---

## Background

Build a CLI tool whose behavior is fully determined by plugins dropped into a `plugins/` directory. The core app never imports plugins by name — it discovers and loads them automatically at startup.

---

## Requirements

### Core App (`app.py`)

```
python app.py <command> [args...]
```

- On startup, discovers all modules in `plugins/` and loads them
- Each plugin registers one or more **commands** it can handle
- The app dispatches to the right plugin based on the command name
- If no plugin handles the command, print `"Unknown command: X"` and list available commands
- `python app.py help` — prints all available commands with their descriptions

---

### Plugin Interface

Define an abstract base class in `plugin_base.py`:

```python
class BasePlugin(ABC):
    name: str          # unique command name, e.g. "greet"
    description: str   # shown in help

    @abstractmethod
    def run(self, args: list[str]) -> None: ...
```

Plugins register themselves automatically — the core app does NOT need to know their names.

---

### Plugins to Implement

Create these 3 plugins in `plugins/`:

**`plugins/greet_plugin.py`**
Command: `greet`
Usage: `python app.py greet Alice`
Output: `Hello, Alice! Today is 2026-03-26.`

**`plugins/word_count_plugin.py`**
Command: `wordcount`
Usage: `python app.py wordcount path/to/file.txt`
Output:
```
File: path/to/file.txt
Lines:  42
Words:  318
Chars: 1872
```

**`plugins/reverse_plugin.py`**
Command: `reverse`
Usage: `python app.py reverse "hello world"`
Output: `dlrow olleh`

---

## Auto-Registration (the interesting part)

Plugins must self-register without any explicit import in `app.py`. Two valid approaches:

**Option A:** Use `__init_subclass__` in `BasePlugin` to build a registry:
```python
class BasePlugin(ABC):
    _registry = {}

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        if hasattr(cls, 'name'):
            BasePlugin._registry[cls.name] = cls
```

**Option B:** Use a class decorator `@register_plugin` that adds to a global dict.

Pick one and explain in a comment why you chose it.

---

## Discovery

In `app.py`, load all plugin modules before dispatch:
```python
import pkgutil, importlib
for finder, name, _ in pkgutil.iter_modules(['plugins']):
    importlib.import_module(f'plugins.{name}')
```
Just importing the module is enough to trigger `__init_subclass__`.

---

## Constraints

- `app.py` must NOT import any plugin by name
- Adding a new plugin must require ZERO changes to `app.py` or `plugin_base.py`
- Each plugin file must be self-contained

---

## Hints

<details>
<summary>Hint 1 — Why this works</summary>
Python executes class bodies at import time. `__init_subclass__` fires when a subclass is defined. So importing a plugin module causes its class to be defined, which triggers registration — all without `app.py` knowing the plugin exists.
</details>

<details>
<summary>Hint 2 — plugins/__init__.py</summary>
Create an empty `plugins/__init__.py` so Python treats `plugins/` as a package, which `pkgutil.iter_modules` requires.
</details>
