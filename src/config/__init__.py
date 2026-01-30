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
from src.config.parsing import Parsing

__all__ = [
    "Parsing",
]
