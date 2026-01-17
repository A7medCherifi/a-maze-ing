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
from typing import List

class Parsing:
    def __init__(self, pathfile: str):
        self.pathfile = pathfile
        self.maze_param = {}
        self.required_keys = ["WIDTH", "HEIGHT", "ENTRY", "EXIT", "OUTPUT_FILE", "PERFECT"]

    def parse(self) -> dict[str: any]:
        try:
            with open(self.pathfile, 'r') as this_file:
                all_lines: List[str] =this_file.readlines()
                for line in all_lines:
                    if not line or line.startswith('#'):
                        continue
                    if '=' not in line:
                        continue
                    else:
                        parts = line.split('=', 1)
                        key = parts[0].strip().upper()
                        value = parts[1].strip()
                        self.maze_param[key] = value
        except Exception:
            print("Error in the file opening")
    def _check_keys(self):
        for key in self.required_keys:
            if key not in  self.maze_param:
                 raise KeyError

