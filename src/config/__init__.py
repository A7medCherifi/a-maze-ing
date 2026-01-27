"""
Configuration Module.

This module is responsible for reading, parsing, and validating configuration
files for the maze generator. Configuration files define maze parameters such
as dimensions (width and height), entry and exit coordinates, output file
location, and whether the maze should be perfect (single path solution).

The module consists of:
- parser: Reads configuration files and extracts KEY=VALUE pairs, ignoring
  comments and handling file I/O errors gracefully
- validator: Validates parsed configuration values to ensure they are logical,
  within acceptable ranges, and compatible with maze generation requirements

Together, these components ensure that only valid configuration data is passed
to the maze generation system, preventing errors and crashes during execution.
"""
import sys
from typing import List, Any, Dict


class Parsing:
    def __init__(self, pathfile: str):
        self.pathfile = pathfile
        self.maze_param = {}
        self.required_keys = ["WIDTH", "HEIGHT", "ENTRY", "EXIT", "OUTPUT_FILE", "PERFECT"]

    def check_files_key(self):
        try:
            with open(self.pathfile, 'r') as this_file:
                all_lines: List[str] = this_file.readlines()

            for i, line in enumerate(all_lines):
                line = line.strip()
                if not line or line.startswith('#'):
                    continue
                if '=' not in line:
                    raise ValueError(f"Syntax error in line {i + 1}: Missing '='")

                parts = line.split('=', 1)
                key = parts[0].strip().upper()
                value = parts[1].strip()

                if key in self.maze_param:
                    raise ValueError(f"Duplicate key '{key}' found in line {i + 1}")

                self.maze_param[key] = value

        except FileNotFoundError:
            raise ValueError(f"Configuration file not found: {self.pathfile}")
        except Exception as e:
            raise ValueError(f"Error reading file: {e}")

    def parse(self) -> Dict[str, Any]:
        self.check_files_key()
        self._check_keys()
        self._validate_key_values()
        self._validate_coordinate()
        self._validate_boolean()
        return self.maze_param

    def _check_keys(self):
        for key in self.required_keys:
            if key not in self.maze_param:
                raise ValueError(f"Invalid key: Missing '{key}' in configuration")

    def _validate_key_values(self):
        try:
            self.maze_param["WIDTH"] = int(self.maze_param["WIDTH"])
        except ValueError:
            raise ValueError("Invalid number in WIDTH")

        try:
            self.maze_param["HEIGHT"] = int(self.maze_param["HEIGHT"])
        except ValueError:
            raise ValueError("Invalid number in HEIGHT")

        if self.maze_param["HEIGHT"] <= 2 or self.maze_param["WIDTH"] <= 2:
            raise ValueError("Map dimensions too small (must be > 2)")

        if not self.maze_param["OUTPUT_FILE"].endswith(".txt"):
            raise ValueError("OUTPUT_FILE must end with .txt")

    def _validate_boolean(self):
        val = self.maze_param["PERFECT"].upper()
        if val == "TRUE":
            self.maze_param["PERFECT"] = True
        elif val == "FALSE":
            self.maze_param["PERFECT"] = False
        else:
            raise ValueError("PERFECT param must be TRUE or FALSE")

    def _validate_coordinate(self):
        height = self.maze_param["HEIGHT"]
        width = self.maze_param["WIDTH"]

        part_entry = self.maze_param["ENTRY"].split(",", 1)
        if len(part_entry) != 2:
            raise ValueError("ENTRY coordinate must have two parameters (x,y)")

        try:
            x1 = int(part_entry[0])
            y1 = int(part_entry[1])
        except ValueError:
            raise ValueError("ENTRY parameters should be integers")

        if x1 < 0 or y1 < 0:
            raise ValueError("ENTRY coordinates must be positive")
        if x1 >= width or y1 >= height:
            raise ValueError(f"ENTRY ({x1},{y1}) is out of map bounds ({width}x{height})")

        self.maze_param["ENTRY"] = (x1, y1)

        part_exit = self.maze_param["EXIT"].split(",", 1)
        if len(part_exit) != 2:
            raise ValueError("EXIT coordinate must have two parameters (x,y)")

        try:
            x2 = int(part_exit[0])
            y2 = int(part_exit[1])
        except ValueError:
            raise ValueError("EXIT parameters should be integers")

        if y2 < 0 or x2 < 0:
            raise ValueError("EXIT coordinates must be positive")
        if x2 >= width or y2 >= height:
            raise ValueError(f"EXIT ({x2},{y2}) is out of map bounds ({width}x{height})")

        self.maze_param["EXIT"] = (x2, y2)
        from typing import List, Any, Dict

        class Parsing:
            def __init__(self, pathfile: str):
                self.pathfile = pathfile
                self.maze_param = {}
                self.required_keys = ["WIDTH", "HEIGHT", "ENTRY", "EXIT", "OUTPUT_FILE", "PERFECT"]

            def check_files_key(self):
                try:
                    with open(self.pathfile, 'r') as this_file:
                        all_lines: List[str] = this_file.readlines()

                    for i, line in enumerate(all_lines):
                        line = line.strip()
                        if not line or line.startswith('#'):
                            continue
                        if '=' not in line:
                            raise ValueError(f"Syntax error in line {i + 1}: Missing '='")

                        parts = line.split('=', 1)
                        key = parts[0].strip().upper()
                        value = parts[1].strip()

                        if key in self.maze_param:
                            raise ValueError(f"Duplicate key '{key}' found in line {i + 1}")

                        self.maze_param[key] = value

                except FileNotFoundError:
                    raise ValueError(f"Configuration file not found: {self.pathfile}")
                except Exception as e:
                    raise ValueError(f"Error reading file: {e}")

            def parse(self) -> Dict[str, Any]:
                self.check_files_key()
                self._check_keys()
                self._validate_key_values()
                self._validate_coordinate()
                self._validate_boolean()
                return self.maze_param

            def _check_keys(self):
                for key in self.required_keys:
                    if key not in self.maze_param:
                        raise ValueError(f"Invalid key: Missing '{key}' in configuration")

            def _validate_key_values(self):
                try:
                    self.maze_param["WIDTH"] = int(self.maze_param["WIDTH"])
                except ValueError:
                    raise ValueError("Invalid number in WIDTH")

                try:
                    self.maze_param["HEIGHT"] = int(self.maze_param["HEIGHT"])
                except ValueError:
                    raise ValueError("Invalid number in HEIGHT")

                if self.maze_param["HEIGHT"] <= 2 or self.maze_param["WIDTH"] <= 2:
                    raise ValueError("Map dimensions too small (must be > 2)")

                if not self.maze_param["OUTPUT_FILE"].endswith(".txt"):
                    raise ValueError("OUTPUT_FILE must end with .txt")

            def _validate_boolean(self):
                val = self.maze_param["PERFECT"].upper()
                if val == "TRUE":
                    self.maze_param["PERFECT"] = True
                elif val == "FALSE":
                    self.maze_param["PERFECT"] = False
                else:
                    raise ValueError("PERFECT param must be TRUE or FALSE")

            def _validate_coordinate(self):
                height = self.maze_param["HEIGHT"]
                width = self.maze_param["WIDTH"]

                part_entry = self.maze_param["ENTRY"].split(",", 1)
                if len(part_entry) != 2:
                    raise ValueError("ENTRY coordinate must have two parameters (x,y)")

                try:
                    x1 = int(part_entry[0])
                    y1 = int(part_entry[1])
                except ValueError:
                    raise ValueError("ENTRY parameters should be integers")

                if x1 < 0 or y1 < 0:
                    raise ValueError("ENTRY coordinates must be positive")
                if x1 >= width or y1 >= height:
                    raise ValueError(f"ENTRY ({x1},{y1}) is out of map bounds ({width}x{height})")

                self.maze_param["ENTRY"] = (x1, y1)

                part_exit = self.maze_param["EXIT"].split(",", 1)
                if len(part_exit) != 2:
                    raise ValueError("EXIT coordinate must have two parameters (x,y)")

                try:
                    x2 = int(part_exit[0])
                    y2 = int(part_exit[1])
                except ValueError:
                    raise ValueError("EXIT parameters should be integers")

                if y2 < 0 or x2 < 0:
                    raise ValueError("EXIT coordinates must be positive")
                if x2 >= width or y2 >= height:
                    raise ValueError(f"EXIT ({x2},{y2}) is out of map bounds ({width}x{height})")

                self.maze_param["EXIT"] = (x2, y2)

                if self.maze_param["ENTRY"] == self.maze_param["EXIT"]:
                    raise ValueError("ENTRY and EXIT cannot be the same coordinates")

        if self.maze_param["ENTRY"] == self.maze_param["EXIT"]:
            raise ValueError("ENTRY and EXIT cannot be the same coordinates")

# if __name__ == "__main__":
#     pathfile = "config.txt"
#     try:
#         parser = Parsing(pathfile)
#         full_parsing = parser.parse()
#         print(full_parsing)
#
#     except ValueError as e:
#         print(f"Configuration Error: {e}")
#         sys.exit(1)
#
#     except Exception as e:
#         print(f"Unexpected Error: {e}")
#         sys.exit(1)
