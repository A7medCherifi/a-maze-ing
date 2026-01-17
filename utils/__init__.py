"""
Utility Functions and Helpers Package.

This package contains common helper functions, utilities, and custom exception
classes that are used across multiple modules in the project. These utilities
promote code reuse, reduce duplication, and provide consistent error handling
throughout the application.

The package consists of:
- file_utils: Provides common file operation utilities such as reading file lines,
  checking file existence, validating file paths, and creating directories. These
  functions abstract away repetitive file I/O operations and provide consistent
  error handling for file-related tasks
- direction_utils: Contains helper functions for working with cardinal directions
  (North, East, South, West) in the maze. Includes conversions between direction
  enums and coordinate offsets, finding opposite directions, and calculating
  movement between cells. These utilities simplify pathfinding and wall manipulation
- error_handler: Defines custom exception classes for different types of errors
  that can occur in the maze generation system (configuration errors, generation
  errors, validation errors). Using custom exceptions allows for more precise
  error handling and clearer error messages to users

These utilities are designed to be generic and reusable, making the codebase
cleaner and more maintainable by centralizing common functionality.
"""