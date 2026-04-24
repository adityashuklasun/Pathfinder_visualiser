# 🧭 Pathfinding Algorithm Visualizer

An interactive web application that visualizes how different pathfinding algorithms explore and find the shortest path on a grid. Built as a **CSE Exploratory Course Project**.

## 🎯 Project Overview

This project provides a visual, hands-on way to understand **four fundamental graph search algorithms**:

| Algorithm | Data Structure | Shortest Path? | Best For |
|-----------|---------------|----------------|----------|
| **BFS** (Breadth-First Search) | Queue | ✅ Yes | Unweighted graphs |
| **DFS** (Depth-First Search) | Stack | ❌ No | Deep exploration, mazes |
| **Dijkstra's Algorithm** | Priority Queue | ✅ Yes | Weighted graphs |
| **A\* Search** | Priority Queue + Heuristic | ✅ Yes | General pathfinding |

## ✨ Features

- **Interactive Grid** — Click and drag to draw walls/obstacles
- **Draggable Nodes** — Move start (green) and end (red) nodes anywhere
- **4 Algorithms** — BFS, DFS, Dijkstra's, A* with animated visualization
- **3 Maze Patterns** — Recursive Division, Random, and Spiral mazes
- **Speed Control** — Fast, Medium, and Slow animation speeds
- **Real-time Stats** — Nodes visited, path length, and time taken
- **Beautiful Animations** — Wave-like node exploration with golden path highlighting
- **Responsive Design** — Works on desktop and mobile browsers
- **Dark Theme** — Premium glassmorphism UI with particle effects

## 🚀 How to Run

### Web Application
Simply open `index.html` in any modern web browser:
```
Open index.html in Chrome, Firefox, Edge, or Safari
```

No installation or server required — it's a pure HTML/CSS/JavaScript application!

### Generate PowerPoint Presentation
```bash
pip install python-pptx
python create_ppt.py
```
This creates `Pathfinding_Algorithm_Visualizer.pptx` — a 14-slide professional presentation.

## 📁 Project Structure

```
New_project/
├── index.html          # Main web application (HTML structure)
├── style.css           # Premium dark theme with animations
├── app.js              # Algorithm implementations & visualization engine
├── create_ppt.py       # PowerPoint presentation generator
├── README.md           # Project documentation (this file)
└── Pathfinding_Algorithm_Visualizer.pptx  # Generated presentation
```

## 🎮 How to Use

1. **Draw Walls**: Click and drag on empty cells to create obstacles
2. **Move Nodes**: Drag the green (start) or red (end) nodes to reposition them
3. **Select Algorithm**: Choose from BFS, DFS, Dijkstra's, or A* from the dropdown
4. **Visualize**: Click the "Visualize" button to watch the algorithm in action
5. **Generate Maze**: Click "Generate Maze" for auto-generated maze patterns
6. **Compare**: Clear the path and try a different algorithm on the same maze

## 🧠 Algorithm Details

### Breadth-First Search (BFS)
- Explores nodes **level by level** using a FIFO queue
- **Guarantees** the shortest path in unweighted graphs
- Time: O(V + E), Space: O(V)

### Depth-First Search (DFS)
- Explores **as deep as possible** before backtracking using a LIFO stack
- Does **NOT** guarantee the shortest path
- Time: O(V + E), Space: O(V)

### Dijkstra's Algorithm
- Uses a **priority queue** to always expand the closest unvisited node
- **Guarantees** the shortest path in weighted graphs
- Time: O((V + E) log V), Space: O(V)

### A* Search Algorithm
- Combines Dijkstra's with a **heuristic function**: f(n) = g(n) + h(n)
- Uses **Manhattan distance** as the heuristic for grid-based pathfinding
- **Guarantees** the shortest path with an admissible heuristic
- Time: O(E log V), Space: O(V)

## 🛠️ Tech Stack

- **HTML5** — Semantic structure and accessible markup
- **CSS3** — Custom properties, keyframe animations, glassmorphism, responsive grid
- **JavaScript (ES6+)** — Classes, modules, Canvas API, DOM manipulation
- **Python** — PowerPoint generation with `python-pptx` library

## 📝 Course Information

**Course**: Computer Science & Engineering — Exploratory Course  
**Topic**: Data Structures & Algorithms — Graph Search  
**Core CS Concepts**: Graphs, Queues, Stacks, Priority Queues, Heuristics, Complexity Analysis

---

Built with ❤️ for learning algorithms visually.
