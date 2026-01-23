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
                        print(f"Syntax error in line {i+1} ")
                        exit()
                    parts = line.split('=', 1)
                    key = parts[0].strip().upper()
                    value = parts[1].strip()
                    self.maze_param[key] = value

        except Exception as e:
            print(e)

    #print(f"Error in the file opening: {e}")
    def parse(self) -> Dict[str, Any]:
        self.check_files_key()
        self._check_keys()
        self._validate_key_values()
        self._validate_coordinate()

    def _check_keys(self):
        for key in self.required_keys:
            try:
                if key not in  self.maze_param:
                    raise KeyError("Invalid key")
            except KeyError as e:
                print(e)

    def _validate_key_values(self):
        try:
            try:
                self.maze_param["WIDTH"] = int(self.maze_param["WIDTH"])
            except ValueError:
                raise ValueError("Invalid number in width")
            try:
                self.maze_param["HEIGHT"] = int(self.maze_param["HEIGHT"])
            except ValueError:
                raise ValueError("Invalid number in height")

            if self.maze_param["HEIGHT"] <= 2  and  self.maze_param["WIDTH"] <= 2:
                raise ValueError("Map can not be generated")
        except ValueError as e:
            print(f"Error: {e}")
            sys.exit(1)



    def _validate_coordinate(self):
        try:
            part_entry = self.maze_param["ENTRY"].split(",", 1)
            try:
                if len(part_entry) != 2:
                    raise ValueError("Entry Coordinate must have two param")
            except ValueError as e:
                print(f"Error {e}")
                sys.exit(1)
            try:
                x1 = int(part_entry[0])
                y1 = int(part_entry[1])
            except ValueError:
                print("Entry param should be int")
                sys.exit(1)
            try:
                if x1 < 0 or y1 < 0:
                    raise ValueError("Entry coordinate should be positive")
            except ValueError as e:
                print(e)
                sys.exit(1)
            self.maze_param["ENTRY"] = (x1, y1)
        except Exception as e:
            print(f"Error {e}")
        try:
            part_exit = self.maze_param["EXIT"].split(",", 1)
            try:
                if len(part_exit) != 2:
                    raise ValueError("EXIT coordinate must have two param")
            except ValueError as e:
                print(f"Error {e}")
                sys.exit(1)
            try:
                 x2 = int(part_exit[0])
                 y2 = int(part_exit[1])
            except ValueError:
                print("Exit param should be integer")
                sys.exit(1)
            try:
                if y2 < 0 or x2 < 0:
                    raise ValueError("Exit coordinate should be positive")
            except ValueError as e:
                print(e)
                sys.exit(1)
            self.maze_param["EXIT"] = (x2, y2)
        except Exception as e:
            print(f"Error {e}")
            sys.exit(1)




# if __name__ == "__main__":
#     pathfile = "config.txt"
#     parser = Parsing(pathfile)
#     parser.parse()
#     print(parser.maze_param)
