# %%
import os
import json
import configparser

print("ConfigManager class is being defined...")


class ConfigManager:
    def __init__(self, path: str):
        self.path = path

    @classmethod
    def from_file(cls, path: str):
        print(f"Attempting to load config file from {path}...")
        if not os.path.exists(path):
            raise FileNotFoundError(f"File {path} does not exist.")
        elif not path.lower().endswith(".json") and not path.lower().endswith(".ini"):
            raise ValueError(f"File {path} is not a valid config file.")
        print(f"Config file {path} loaded successfully.")
        return cls(path)

    def get(self, key, default=None):
        returval = None
        if self.path.lower().endswith(".json"):
            with open(self.path, "r") as f:
                config = json.load(f)
                key = key.split(".")
                value = config
                for i in key:
                    value = value.get(i)
                    if value is None:
                        print(
                            f"Key {key} not found in config, returning default value."
                        )
                        return default
                returval = value

        elif self.path.lower().endswith(".ini"):
            config = configparser.ConfigParser()
            config.read(self.path)
            value = config
            for section in key.split("."):
                try:
                    value = value[section]
                except KeyError:
                    print(f"Section {section} not found in config, returning None.")
                    value = None
                    return default
            returval = value

        try:
            returval = int(returval)
            print(f"Value for key {key} is {returval}. with type {type(returval)}")
            return returval
        except (ValueError, TypeError):
            pass
        try:
            returval = float(returval)
            print(f"Value for key {key} is {returval}. with type {type(returval)}")
            return returval
        except (ValueError, TypeError):
            pass
        try:
            if returval.lower() in ["true", "false"]:
                if returval.lower() == "true":
                    returval = True
                    print(
                        f"Value for key {key} is {returval}. with type {type(returval)}"
                    )
                    return returval
                elif returval.lower() == "false":
                    returval = False
                    print(
                        f"Value for key {key} is {returval}. with type {type(returval)}"
                    )
                    return returval
                else:
                    pass
        except (ValueError, TypeError):
            pass
        try:
            returval = returval.lower()
            print(f"Value for key {key} is {returval}. with type {type(returval)}")
            return returval
        except (AttributeError, TypeError):
            print(f"Value for key {key} is not a string, cannot convert to lowercase.")

    def set(self, key, value):
        if self.path.lower().endswith(".json"):
            with open(self.path, "r") as f:
                config = json.load(f)
                keys = key.split(".")
                d = config
                if (
                    len(keys) == 1
                ):  # If there is only one key, set it directly in the config
                    config[key] = value
                for k in keys[:-1]:
                    print(f"Processing key: {k} in path: {key}")
                    if d.get(k) is None:
                        print(
                            f"Key {k} not found in config, creating new nested dictionary."
                        )
                        if (
                            k == keys[-2]
                        ):  # If this is the last key before the final one, set it to the value
                            d[k] = value
                        else:  # Otherwise, create an empty dictionary for the next level
                            d = d.setdefault(k, {})
                    else:
                        d = d[k]  # Move down to the next level of the dictionary
                        d[keys[-1]] = value  # Set the final key to the value
            with open(self.path, "w") as w:
                json.dump(config, w, indent=4)

        if self.path.lower().endswith(".ini"):
            try:
                config = configparser.ConfigParser()
                config.read(self.path)
                key_arr = key.split(".")
                if len(key_arr) != 2:
                    raise ValueError
                section, option = key_arr
                print(f"Processing section: {section}, option: {option} in path: {key}")
            except ValueError:
                print(
                    f"Key {key} is not in the correct format, must be in the form 'section.option'."
                )
                return None
            if not config.has_section(section):
                print(f"Section {section} not found in config, creating new section.")
                config.add_section(section)
            print(f"Setting option {option} in section {section} to value {value}.")
            config.set(section, option, str(value))
            with open(self.path, "w") as w:
                config.write(w)


print("ConfigManager defined:", ConfigManager)
# %%

# test cases:
myPath = "/Users/mkevelasco/vscode_projects/All_Testing/python_challenges/03_config_manager/app_config.json"
myPath2 = "/Users/mkevelasco/vscode_projects/All_Testing/python_challenges/03_config_manager/app_config.ini"
conf = ConfigManager.from_file(myPath)
conf2 = ConfigManager.from_file(myPath2)
print(conf.get("database.host"))
print(conf.get("database.port"))
print(conf.get("database.user"))
print(conf.get("database.ssl"))
print(conf2.get("database.host"))
print(conf2.get("database.port"))
print(conf2.get("database.user"))
print(conf2.get("database.ssl"))
print(conf.set("database.password", "new_password"))
print(conf.get("database.password"))
print(conf2.set("database.password", "new_password"))
print(conf2.get("database.password"))
