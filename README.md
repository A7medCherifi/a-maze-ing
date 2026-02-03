_This project has been created as part of the 42 Network curriculum by acherifi, abourach._

---

## 📋 Description

**a-maze-ing** is an interactive maze generator and solver built with Python. The project creates perfect or imperfect mazes using the Recursive Backtracking algorithm and visualizes them in a terminal interface with animations using curses. Users can generate mazes, solve them using the Breadth-First Search (BFS) pathfinding algorithm, and interact with the visualization in real-time. The project also includes a special "42" pattern in center and supports configuration through external files.

### Key Features
- 🎨 **Interactive Terminal UI** with color-coded visualization
- 🔄 **Animated Maze Generation** using Recursive Backtracking
- 🧩 **Perfect & Imperfect Maze Support**
- 🎯 **BFS Pathfinding Algorithm** with animated solution display
- 🎭 **"42" Pattern** embedded in the maze
- ⚙️ **Configurable Parameters** via external configuration file
- 💾 **Maze Export** in hex-encoded format
- 📦 **Reusable Module** for easy integration

---

## 🚀 Instructions

### Prerequisites
- Python 3.10 or higher

### Installation

**Just want to run the maze? No installation needed!**

```bash
# Clone the repository
git clone https://github.com/A7medCherifi/a-maze-ing.git
cd a-maze-ing

# Run directly
python3 a_maze_ing.py config.txt
```

#### Option 2: Manual Installation
```bash
# Clone the repository
git clone https://github.com/A7medCherifi/a-maze-ing.git
cd a-maze-ing

# install the Mazegen
make install

# Run the application
make run
# or
python3 a_maze_ing.py config.txt
```

### Usage

Run the program with a configuration file:
```bash
python3 a_maze_ing.py config.txt
```

### Interactive Controls

Once the maze is displayed, use the following keyboard controls:

| Key | Action |
|-----|--------|
| `G` | Generate a new maze |
| `C` | Change maze color randomly |
| `S` | Show/hide the solution path |
| `Q` | Quit the application |

### Demo

![Maze Demo](demo.gif)
_Interactive maze generation and solving demonstration_

---

## 📚 Resources

[Recursive Backtracking Maze genration](https://aryanab.medium.com/maze-generation-recursive-backtracking-5981bc5cc766) \
[Breadth First Search (BFS)](https://www.youtube.com/watch?v=D14YK-0MtcQ&list=PLWF9TXck7O_zsqnufs62t26_LJnLo4VRA&index=5) \
[1. How to generate a Maze](https://www.youtube.com/watch?v=uctN47p_KVk) \
[2. How to generate a Maze](https://www.youtube.com/watch?v=ioUl1M77hww) \
[Drawing Box](https://en.wikipedia.org/wiki/Box-drawing_characters) \
[Curses playlist Tutorial](https://www.youtube.com/watch?v=Db4oc8qc9RU) 




---

## ⚙️ Configuration File

The project uses a simple text-based configuration file to customize maze generation.

### Configuration Parameters

#### Example `config.txt`:
```
WIDTH=25
HEIGHT=25
ENTRY=0,0
EXIT=24,24
OUTPUT_FILE=maze.txt
PERFECT=True
SEED=None
```

---

## 🧮 Maze Generation Algorithm

### Chosen Algorithm: **Recursive Backtracking (Depth-First Search)**

The Recursive Backtracking algorithm, also known as the (DFS) algorithm, is a classic maze generation technique that creates perfect mazes.

### How It Works:

1. **Start** at a random cell and mark it as visited
2. **Choose** a random unvisited neighbor
3. **Remove** the wall between the current cell and the chosen neighbor
4. **Backtrack** when there are no unvisited neighbors, backtrack your way intel finding one
6. **Repeat** until all cells have been visited

### Why This Algorithm?

**Simplicity**: Easy to understand and implement, making it perfect for a learning project \
**Perfect Mazes**: Guarantees a perfect maze (exactly one path between any two points) \
**Extensibility**: Easy to modify for imperfect mazes by removing additional walls


#### 🎯 Project Fit:
The algorithm aligns perfectly with our project goals: creating an educational, interactive maze generator with smooth animations. Its recursive nature provides natural breakpoints for animation frames, and the guaranteed perfect maze gives us a solid foundation to create imperfect variations.

---

## 📦 Maze Generator Reusable Module

The maze generator has been designed as a reusable Python module that can be easily integrated into other projects.

### Module Structure

```
mazegen/
├── __init__.py          # Package initialization and exports
└── generator.py         # Core maze generation logic
```

### Installation as a Package

```bash
# Install from local directory
pip install -e .

# Or install with Makefile
make install
```

### Basic Usage

```python
from mazegen import MazeGenerator

# Create a maze generator instance
generator = MazeGenerator(width=20, height=20, seed=42, entry=(0,0), exit=(19,19))

# Generate a perfect maze
generator.generate()

# Create an imperfect maze
generator.imperfect_maze()

# Generate path finding
generator.bfs_algo()
```


### Package Configuration

The module is configured using `pyproject.toml` , making it compatible with pip and other package managers.

---

## 👥 Team and Project Management

### Team Roles

#### **acherifi** - Visual & Generation Lead
- Maze drawing and rendering system
- Animation implementation for maze generation
- "42" pattern design and integration
- Recursive Backtracking algorithm implementation
- Imperfect maze generation (wall removal logic)
- Maze encoding system
- Banner and loading screen design

#### **abourach** - Algorithm & Infrastructure Lead
- BFS pathfinding algorithm implementation
- Solution path animation system
- Makefile creation and build automation
- Python packaging configuration (pyproject.toml)
- Configuration file parsing system
- Reusable module architecture
- Package installation via pip integration

---

### Project Timeline

#### 📅 Initial Planning
- **Estimated Duration**: 2 weeks
- **Actual Duration**: ~2 weeks 
- **Status**: Completed on schedule

---

### Retrospective

#### ✅ What Worked Well

**acherifi:**
> "The encoding and backtracking algorithm implementation went surprisingly smooth! Initially, I thought these would be the most challenging parts, but they turned out to be easier than expected. The logical flow made sense once I broke down the problem into smaller steps."

**abourach:**
> "After struggling initially with the BFS algorithm concept, finding the right video tutorial made everything click. Once the theory was clear, the implementation came together naturally. The modular architecture also made it easy to integrate different components."


---

#### 🔧 What Could Be Improved

**acherifi:**
> "The maze drawing code works well but feels more complex than it needs to be. There's definitely room for simplification and optimization. Given more time, I'd refactor it to be cleaner and more maintainable, and also i think if i had more time on this project i can add many other bonuses easy lol."

**abourach:**
> "The actual issue was just a matter of time. If I had more time, I could think about implementing more advanced and efficient algorithms like A* or Dijkstra's."


---

### 🛠️ Tools & Technologies

| Tool | Purpose | Usage |
|------|---------|-------|
| **Git** | Version control | Managing code changes and collaboration |
| **GitHub** | Repository hosting | Code storage, collaboration, and project management |
| **Python 3.10+** | Programming language | Core development |
| **Curses** | Terminal UI | Interactive interface and animations |
| **Make** | Build automation | Simplifying installation and execution |
| **pip** | Package management | Module installation and distribution |

---

## 🎯 Future Enhancements

- Additional maze generation algorithms (Prim's, Kruskal's)
- Multiple pathfinding algorithms (A*, Dijkstra's)
- Maze modes input
- player race mode

---

## AI Usage

- Explain more about the algorithms
- Ideas for optimizing code
- Helping in Drawing the Maze
- Explaining some deep concept in packaging
- Helping with structuring this beautiful README file

---
