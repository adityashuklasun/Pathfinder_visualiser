/**
 * ========================================
 * PATHFINDING ALGORITHM VISUALIZER
 * CSE Exploratory Course Project
 * ========================================
 * 
 * Algorithms implemented:
 * - Breadth-First Search (BFS)
 * - Depth-First Search (DFS)
 * - Dijkstra's Algorithm
 * - A* Search Algorithm
 * 
 * Features:
 * - Interactive grid with wall drawing
 * - Draggable start/end nodes
 * - Multiple maze generation patterns
 * - Real-time statistics
 * - Beautiful animations
 * ========================================
 */

// ==========================================
// CONFIGURATION
// ==========================================
const CONFIG = {
    SPEED: {
        fast:   { visit: 8,   path: 25  },
        medium: { visit: 25,  path: 50  },
        slow:   { visit: 60,  path: 100 }
    },
    DEFAULT_START: { row: 10, col: 5 },
    DEFAULT_END:   { row: 10, col: 35 },
    MIN_COLS: 15,
    MIN_ROWS: 10,
    MAX_COLS: 60,
    MAX_ROWS: 30,
    CELL_SIZE: 28,
    CELL_GAP: 1
};

// ==========================================
// STATE
// ==========================================
let grid = [];
let rows = 0;
let cols = 0;
let startNode = null;
let endNode = null;
let isMouseDown = false;
let isDraggingStart = false;
let isDraggingEnd = false;
let isRunning = false;
let animationTimeouts = [];

// ==========================================
// DOM REFERENCES
// ==========================================
const gridContainer = document.getElementById('grid-container');
const algorithmSelect = document.getElementById('algorithm-select');
const speedSelect = document.getElementById('speed-select');
const mazeSelect = document.getElementById('maze-select');
const visualizeBtn = document.getElementById('visualize-btn');
const mazeBtn = document.getElementById('maze-btn');
const clearBtn = document.getElementById('clear-btn');
const clearPathBtn = document.getElementById('clear-path-btn');
const statAlgo = document.getElementById('stat-algo');
const statVisited = document.getElementById('stat-visited');
const statPath = document.getElementById('stat-path');
const statTime = document.getElementById('stat-time');

// ==========================================
// NODE CLASS
// ==========================================
class Node {
    constructor(row, col) {
        this.row = row;
        this.col = col;
        this.isWall = false;
        this.isStart = false;
        this.isEnd = false;
        this.isVisited = false;
        this.isPath = false;
        this.distance = Infinity;
        this.heuristic = 0;
        this.totalCost = Infinity;
        this.previousNode = null;
        this.element = null;
    }

    reset() {
        this.isWall = false;
        this.isVisited = false;
        this.isPath = false;
        this.distance = Infinity;
        this.heuristic = 0;
        this.totalCost = Infinity;
        this.previousNode = null;
        this.updateVisual();
    }

    clearPath() {
        this.isVisited = false;
        this.isPath = false;
        this.distance = Infinity;
        this.heuristic = 0;
        this.totalCost = Infinity;
        this.previousNode = null;
        if (!this.isWall && !this.isStart && !this.isEnd) {
            this.element.className = 'node';
        }
        if (this.isStart) {
            this.element.className = 'node node-start';
        }
        if (this.isEnd) {
            this.element.className = 'node node-end';
        }
    }

    updateVisual() {
        if (this.isStart) {
            this.element.className = 'node node-start';
        } else if (this.isEnd) {
            this.element.className = 'node node-end';
        } else if (this.isWall) {
            this.element.className = 'node node-wall';
        } else {
            this.element.className = 'node';
        }
    }
}

// ==========================================
// GRID MANAGEMENT
// ==========================================
function calculateGridSize() {
    const headerHeight = 70;
    const statsHeight = 70;
    const legendHeight = 40;
    const infoHeight = 200;
    const footerHeight = 50;
    const padding = 80;

    const availableWidth = window.innerWidth - 60;
    const availableHeight = window.innerHeight - headerHeight - statsHeight - legendHeight - infoHeight - footerHeight - padding;

    const cellTotal = CONFIG.CELL_SIZE + CONFIG.CELL_GAP;

    cols = Math.floor(availableWidth / cellTotal);
    rows = Math.floor(availableHeight / cellTotal);

    cols = Math.max(CONFIG.MIN_COLS, Math.min(CONFIG.MAX_COLS, cols));
    rows = Math.max(CONFIG.MIN_ROWS, Math.min(CONFIG.MAX_ROWS, rows));
}

function createGrid() {
    calculateGridSize();

    grid = [];
    gridContainer.innerHTML = '';

    const gridElement = document.createElement('div');
    gridElement.className = 'grid';
    gridElement.style.gridTemplateColumns = `repeat(${cols}, var(--cell-size))`;
    gridElement.style.gridTemplateRows = `repeat(${rows}, var(--cell-size))`;

    for (let r = 0; r < rows; r++) {
        const row = [];
        for (let c = 0; c < cols; c++) {
            const node = new Node(r, c);
            const cellEl = document.createElement('div');
            cellEl.className = 'node';
            cellEl.dataset.row = r;
            cellEl.dataset.col = c;
            node.element = cellEl;

            // Mouse events
            cellEl.addEventListener('mousedown', (e) => handleMouseDown(e, node));
            cellEl.addEventListener('mouseenter', (e) => handleMouseEnter(e, node));
            cellEl.addEventListener('mouseup', () => handleMouseUp());

            // Touch events for mobile
            cellEl.addEventListener('touchstart', (e) => {
                e.preventDefault();
                handleMouseDown(e, node);
            });
            cellEl.addEventListener('touchmove', (e) => {
                e.preventDefault();
                const touch = e.touches[0];
                const el = document.elementFromPoint(touch.clientX, touch.clientY);
                if (el && el.dataset.row !== undefined) {
                    const r = parseInt(el.dataset.row);
                    const c = parseInt(el.dataset.col);
                    handleMouseEnter(e, grid[r][c]);
                }
            });
            cellEl.addEventListener('touchend', () => handleMouseUp());

            gridElement.appendChild(cellEl);
            row.push(node);
        }
        grid.push(row);
    }

    gridContainer.appendChild(gridElement);

    // Set start and end nodes
    const startRow = Math.min(CONFIG.DEFAULT_START.row, rows - 2);
    const startCol = Math.min(CONFIG.DEFAULT_START.col, cols - 2);
    const endRow = Math.min(CONFIG.DEFAULT_END.row, rows - 2);
    const endCol = Math.min(CONFIG.DEFAULT_END.col, cols - 2);

    startNode = grid[startRow][startCol];
    endNode = grid[endRow][endCol];
    startNode.isStart = true;
    endNode.isEnd = true;
    startNode.updateVisual();
    endNode.updateVisual();
}

// ==========================================
// USER INTERACTION
// ==========================================
function handleMouseDown(e, node) {
    if (isRunning) return;
    e.preventDefault();
    isMouseDown = true;

    if (node.isStart) {
        isDraggingStart = true;
    } else if (node.isEnd) {
        isDraggingEnd = true;
    } else {
        node.isWall = !node.isWall;
        node.updateVisual();
    }
}

function handleMouseEnter(e, node) {
    if (!isMouseDown || isRunning) return;

    if (isDraggingStart && !node.isEnd && !node.isWall) {
        startNode.isStart = false;
        startNode.updateVisual();
        node.isStart = true;
        startNode = node;
        node.updateVisual();
    } else if (isDraggingEnd && !node.isStart && !node.isWall) {
        endNode.isEnd = false;
        endNode.updateVisual();
        node.isEnd = true;
        endNode = node;
        node.updateVisual();
    } else if (!isDraggingStart && !isDraggingEnd && !node.isStart && !node.isEnd) {
        node.isWall = true;
        node.updateVisual();
    }
}

function handleMouseUp() {
    isMouseDown = false;
    isDraggingStart = false;
    isDraggingEnd = false;
}

document.addEventListener('mouseup', handleMouseUp);

// ==========================================
// ALGORITHMS
// ==========================================

/**
 * Breadth-First Search (BFS)
 * - Uses a queue (FIFO)
 * - Guarantees shortest path in unweighted graphs
 * - Time: O(V + E), Space: O(V)
 */
function bfs() {
    const visitedOrder = [];
    const queue = [startNode];
    startNode.isVisited = true;

    while (queue.length > 0) {
        const current = queue.shift();
        visitedOrder.push(current);

        if (current === endNode) {
            return visitedOrder;
        }

        const neighbors = getNeighbors(current);
        for (const neighbor of neighbors) {
            if (!neighbor.isVisited && !neighbor.isWall) {
                neighbor.isVisited = true;
                neighbor.previousNode = current;
                queue.push(neighbor);
            }
        }
    }

    return visitedOrder; // No path found
}

/**
 * Depth-First Search (DFS)
 * - Uses a stack (LIFO)
 * - Does NOT guarantee shortest path
 * - Time: O(V + E), Space: O(V)
 */
function dfs() {
    const visitedOrder = [];
    const stack = [startNode];
    const visited = new Set();

    while (stack.length > 0) {
        const current = stack.pop();
        const key = `${current.row}-${current.col}`;

        if (visited.has(key)) continue;
        visited.add(key);
        current.isVisited = true;
        visitedOrder.push(current);

        if (current === endNode) {
            return visitedOrder;
        }

        const neighbors = getNeighbors(current);
        // Reverse to maintain a natural exploration order
        for (let i = neighbors.length - 1; i >= 0; i--) {
            const neighbor = neighbors[i];
            const nKey = `${neighbor.row}-${neighbor.col}`;
            if (!visited.has(nKey) && !neighbor.isWall) {
                neighbor.previousNode = current;
                stack.push(neighbor);
            }
        }
    }

    return visitedOrder;
}

/**
 * Dijkstra's Algorithm
 * - Uses a priority queue (min distance)
 * - Guarantees shortest path in weighted graphs
 * - Time: O((V + E) log V) with binary heap
 */
function dijkstra() {
    const visitedOrder = [];
    startNode.distance = 0;

    const unvisited = getAllNodes();

    while (unvisited.length > 0) {
        // Sort by distance (simple approach for clarity)
        unvisited.sort((a, b) => a.distance - b.distance);
        const closest = unvisited.shift();

        // Skip walls
        if (closest.isWall) continue;

        // If the closest node is at infinity, we're trapped
        if (closest.distance === Infinity) {
            return visitedOrder;
        }

        closest.isVisited = true;
        visitedOrder.push(closest);

        if (closest === endNode) {
            return visitedOrder;
        }

        const neighbors = getNeighbors(closest);
        for (const neighbor of neighbors) {
            if (!neighbor.isVisited && !neighbor.isWall) {
                const newDist = closest.distance + 1;
                if (newDist < neighbor.distance) {
                    neighbor.distance = newDist;
                    neighbor.previousNode = closest;
                }
            }
        }
    }

    return visitedOrder;
}

/**
 * A* Search Algorithm
 * - Uses a priority queue with f(n) = g(n) + h(n)
 * - g(n): cost from start to current node
 * - h(n): heuristic estimate from current to end
 * - Guarantees shortest path with admissible heuristic
 * - Time: O(E log V), Space: O(V)
 */
function aStar() {
    const visitedOrder = [];
    startNode.distance = 0;
    startNode.heuristic = manhattanDistance(startNode, endNode);
    startNode.totalCost = startNode.heuristic;

    const openSet = [startNode];
    const closedSet = new Set();

    while (openSet.length > 0) {
        // Sort by total cost (f = g + h)
        openSet.sort((a, b) => a.totalCost - b.totalCost || a.heuristic - b.heuristic);
        const current = openSet.shift();

        const key = `${current.row}-${current.col}`;
        if (closedSet.has(key)) continue;

        current.isVisited = true;
        visitedOrder.push(current);

        if (current === endNode) {
            return visitedOrder;
        }

        closedSet.add(key);

        const neighbors = getNeighbors(current);
        for (const neighbor of neighbors) {
            const nKey = `${neighbor.row}-${neighbor.col}`;
            if (closedSet.has(nKey) || neighbor.isWall) continue;

            const tentativeG = current.distance + 1;

            if (tentativeG < neighbor.distance) {
                neighbor.distance = tentativeG;
                neighbor.heuristic = manhattanDistance(neighbor, endNode);
                neighbor.totalCost = neighbor.distance + neighbor.heuristic;
                neighbor.previousNode = current;

                if (!openSet.includes(neighbor)) {
                    openSet.push(neighbor);
                }
            }
        }
    }

    return visitedOrder;
}

// ==========================================
// ALGORITHM HELPERS
// ==========================================
function getNeighbors(node) {
    const neighbors = [];
    const { row, col } = node;

    // Up, Right, Down, Left
    if (row > 0) neighbors.push(grid[row - 1][col]);
    if (col < cols - 1) neighbors.push(grid[row][col + 1]);
    if (row < rows - 1) neighbors.push(grid[row + 1][col]);
    if (col > 0) neighbors.push(grid[row][col - 1]);

    return neighbors;
}

function getAllNodes() {
    const nodes = [];
    for (const row of grid) {
        for (const node of row) {
            nodes.push(node);
        }
    }
    return nodes;
}

function manhattanDistance(nodeA, nodeB) {
    return Math.abs(nodeA.row - nodeB.row) + Math.abs(nodeA.col - nodeB.col);
}

function getShortestPath() {
    const path = [];
    let current = endNode;

    while (current !== null) {
        path.unshift(current);
        current = current.previousNode;
    }

    // Verify path starts at start node
    if (path.length > 0 && path[0] === startNode) {
        return path;
    }

    return []; // No valid path
}

// ==========================================
// ANIMATION ENGINE
// ==========================================
function clearAnimationTimeouts() {
    for (const timeout of animationTimeouts) {
        clearTimeout(timeout);
    }
    animationTimeouts = [];
}

function animateAlgorithm(visitedOrder, path, timeTaken) {
    const speed = CONFIG.SPEED[speedSelect.value];
    isRunning = true;
    document.body.classList.add('running');

    // Animate visited nodes
    for (let i = 0; i < visitedOrder.length; i++) {
        const timeout = setTimeout(() => {
            const node = visitedOrder[i];
            if (!node.isStart && !node.isEnd) {
                node.element.classList.add('node-visited');
            }
            // Update visited counter live
            statVisited.innerHTML = `<span class="stat-number">${i + 1}</span>`;
        }, speed.visit * i);
        animationTimeouts.push(timeout);
    }

    // After visited animation, animate the path
    const pathStartDelay = speed.visit * visitedOrder.length;

    if (path.length > 0) {
        for (let i = 0; i < path.length; i++) {
            const timeout = setTimeout(() => {
                const node = path[i];
                if (!node.isStart && !node.isEnd) {
                    node.element.className = 'node node-path';
                }
                // Update path counter live
                statPath.innerHTML = `<span class="stat-number">${i + 1}</span>`;
            }, pathStartDelay + speed.path * i);
            animationTimeouts.push(timeout);
        }
    }

    // Finish animation
    const totalDuration = pathStartDelay + speed.path * path.length + 100;
    const finishTimeout = setTimeout(() => {
        isRunning = false;
        document.body.classList.remove('running');

        if (path.length === 0) {
            showToast('No path found! The end node is unreachable.', 'error');
        } else {
            showToast(`Path found! ${path.length} nodes, ${timeTaken}ms`, 'success');
        }
    }, totalDuration);
    animationTimeouts.push(finishTimeout);
}

// ==========================================
// MAZE GENERATION
// ==========================================

/**
 * Recursive Division Maze Generation
 * Creates a maze using recursive subdivision of the grid
 */
function generateRecursiveMaze() {
    clearBoard();

    // Add border walls
    for (let r = 0; r < rows; r++) {
        for (let c = 0; c < cols; c++) {
            if (r === 0 || r === rows - 1 || c === 0 || c === cols - 1) {
                if (!grid[r][c].isStart && !grid[r][c].isEnd) {
                    grid[r][c].isWall = true;
                }
            }
        }
    }

    recursiveDivision(1, rows - 2, 1, cols - 2, chooseOrientation(cols - 2, rows - 2));

    // Animate walls appearing
    animateWalls();
}

function recursiveDivision(rowStart, rowEnd, colStart, colEnd, orientation) {
    if (rowEnd < rowStart || colEnd < colStart) return;

    const width = colEnd - colStart;
    const height = rowEnd - rowStart;

    if (width < 2 || height < 2) return;

    const horizontal = orientation === 'horizontal';

    if (horizontal) {
        // Draw horizontal wall
        const possibleRows = [];
        for (let r = rowStart; r <= rowEnd; r += 2) {
            possibleRows.push(r);
        }
        if (possibleRows.length === 0) return;
        const wallRow = possibleRows[Math.floor(Math.random() * possibleRows.length)];

        // Choose passage
        const possiblePassages = [];
        for (let c = colStart; c <= colEnd; c += 2) {
            possiblePassages.push(c);
        }
        if (possiblePassages.length === 0) return;
        const passage = possiblePassages[Math.floor(Math.random() * possiblePassages.length)];

        for (let c = colStart; c <= colEnd; c++) {
            if (c !== passage) {
                const node = grid[wallRow][c];
                if (!node.isStart && !node.isEnd) {
                    node.isWall = true;
                }
            }
        }

        recursiveDivision(rowStart, wallRow - 1, colStart, colEnd, chooseOrientation(colEnd - colStart, wallRow - 1 - rowStart));
        recursiveDivision(wallRow + 1, rowEnd, colStart, colEnd, chooseOrientation(colEnd - colStart, rowEnd - wallRow - 1));
    } else {
        // Draw vertical wall
        const possibleCols = [];
        for (let c = colStart; c <= colEnd; c += 2) {
            possibleCols.push(c);
        }
        if (possibleCols.length === 0) return;
        const wallCol = possibleCols[Math.floor(Math.random() * possibleCols.length)];

        const possiblePassages = [];
        for (let r = rowStart; r <= rowEnd; r += 2) {
            possiblePassages.push(r);
        }
        if (possiblePassages.length === 0) return;
        const passage = possiblePassages[Math.floor(Math.random() * possiblePassages.length)];

        for (let r = rowStart; r <= rowEnd; r++) {
            if (r !== passage) {
                const node = grid[r][wallCol];
                if (!node.isStart && !node.isEnd) {
                    node.isWall = true;
                }
            }
        }

        recursiveDivision(rowStart, rowEnd, colStart, wallCol - 1, chooseOrientation(wallCol - 1 - colStart, rowEnd - rowStart));
        recursiveDivision(rowStart, rowEnd, wallCol + 1, colEnd, chooseOrientation(colEnd - wallCol - 1, rowEnd - rowStart));
    }
}

function chooseOrientation(width, height) {
    if (width < height) return 'horizontal';
    if (height < width) return 'vertical';
    return Math.random() < 0.5 ? 'horizontal' : 'vertical';
}

/**
 * Random Walls Maze
 * Places random walls with ~30% density
 */
function generateRandomMaze() {
    clearBoard();
    const density = 0.3;

    for (let r = 0; r < rows; r++) {
        for (let c = 0; c < cols; c++) {
            const node = grid[r][c];
            if (!node.isStart && !node.isEnd && Math.random() < density) {
                node.isWall = true;
            }
        }
    }

    animateWalls();
}

/**
 * Spiral Maze
 * Creates a spiral pattern of walls
 */
function generateSpiralMaze() {
    clearBoard();

    let top = 0, bottom = rows - 1, left = 0, right = cols - 1;
    let layer = 0;

    while (top <= bottom && left <= right) {
        if (layer % 2 === 0) {
            // Build walls on top row
            for (let c = left; c <= right; c++) {
                if (!grid[top][c].isStart && !grid[top][c].isEnd) {
                    grid[top][c].isWall = true;
                }
            }
            // Leave one opening
            const openCol = left + Math.floor(Math.random() * (right - left + 1));
            grid[top][openCol].isWall = false;
            top++;

            // Build walls on right column
            for (let r = top; r <= bottom; r++) {
                if (!grid[r][right].isStart && !grid[r][right].isEnd) {
                    grid[r][right].isWall = true;
                }
            }
            const openRow1 = top + Math.floor(Math.random() * (bottom - top + 1));
            if (openRow1 <= bottom) grid[openRow1][right].isWall = false;
            right--;

            // Build walls on bottom row
            if (top <= bottom) {
                for (let c = right; c >= left; c--) {
                    if (!grid[bottom][c].isStart && !grid[bottom][c].isEnd) {
                        grid[bottom][c].isWall = true;
                    }
                }
                const openCol2 = left + Math.floor(Math.random() * (right - left + 1));
                if (openCol2 >= left) grid[bottom][openCol2].isWall = false;
                bottom--;
            }

            // Build walls on left column
            if (left <= right) {
                for (let r = bottom; r >= top; r--) {
                    if (!grid[r][left].isStart && !grid[r][left].isEnd) {
                        grid[r][left].isWall = true;
                    }
                }
                const openRow2 = top + Math.floor(Math.random() * (bottom - top + 1));
                if (openRow2 >= top) grid[openRow2][left].isWall = false;
                left++;
            }
        } else {
            top++;
            right--;
            bottom--;
            left++;
        }
        layer++;
    }

    animateWalls();
}

function animateWalls() {
    const wallNodes = [];
    for (let r = 0; r < rows; r++) {
        for (let c = 0; c < cols; c++) {
            if (grid[r][c].isWall) {
                wallNodes.push(grid[r][c]);
            }
        }
    }

    // Animate walls appearing with a wave
    for (let i = 0; i < wallNodes.length; i++) {
        const timeout = setTimeout(() => {
            wallNodes[i].element.className = 'node node-wall';
        }, i * 5);
        animationTimeouts.push(timeout);
    }
}

// ==========================================
// UI ACTIONS
// ==========================================
function clearBoard() {
    if (isRunning) return;
    clearAnimationTimeouts();

    for (const row of grid) {
        for (const node of row) {
            node.reset();
        }
    }

    startNode.isStart = true;
    endNode.isEnd = true;
    startNode.updateVisual();
    endNode.updateVisual();

    resetStats();
}

function clearPath() {
    if (isRunning) return;
    clearAnimationTimeouts();

    for (const row of grid) {
        for (const node of row) {
            node.clearPath();
        }
    }

    resetStats();
}

function resetStats() {
    statAlgo.textContent = '—';
    statVisited.innerHTML = '<span class="stat-number">0</span>';
    statPath.innerHTML = '<span class="stat-number">0</span>';
    statTime.innerHTML = '<span class="stat-number">0</span><span class="stat-unit">ms</span>';

    statAlgo.className = 'stat-value';
    statVisited.className = 'stat-value';
    statPath.className = 'stat-value';
    statTime.className = 'stat-value';
}

function runVisualization() {
    if (isRunning) return;

    // Clear previous path visualization
    clearPath();

    const algorithm = algorithmSelect.value;
    const algoNames = {
        bfs: 'Breadth-First Search',
        dfs: 'Depth-First Search',
        dijkstra: "Dijkstra's Algorithm",
        astar: 'A* Search'
    };

    statAlgo.textContent = algoNames[algorithm];
    statAlgo.classList.add('highlight-cyan');

    // Run the selected algorithm
    const startTime = performance.now();
    let visitedOrder;

    switch (algorithm) {
        case 'bfs':     visitedOrder = bfs(); break;
        case 'dfs':     visitedOrder = dfs(); break;
        case 'dijkstra': visitedOrder = dijkstra(); break;
        case 'astar':   visitedOrder = aStar(); break;
    }

    const endTime = performance.now();
    const timeTaken = Math.round(endTime - startTime);

    const path = getShortestPath();

    // Update stats
    statTime.innerHTML = `<span class="stat-number">${timeTaken}</span><span class="stat-unit">ms</span>`;
    statTime.classList.add('highlight-gold');

    // Animate!
    animateAlgorithm(visitedOrder, path, timeTaken);
}

function generateMaze() {
    if (isRunning) return;

    const mazeType = mazeSelect.value;
    switch (mazeType) {
        case 'recursive': generateRecursiveMaze(); break;
        case 'random':    generateRandomMaze(); break;
        case 'spiral':    generateSpiralMaze(); break;
    }
}

// ==========================================
// TOAST NOTIFICATIONS
// ==========================================
function showToast(message, type = 'info') {
    // Remove existing toast
    const existing = document.querySelector('.toast');
    if (existing) existing.remove();

    const toast = document.createElement('div');
    toast.className = `toast ${type}`;
    toast.textContent = message;
    document.body.appendChild(toast);

    // Trigger animation
    requestAnimationFrame(() => {
        toast.classList.add('show');
    });

    // Auto-hide
    setTimeout(() => {
        toast.classList.remove('show');
        setTimeout(() => toast.remove(), 400);
    }, 3000);
}

// ==========================================
// BACKGROUND PARTICLES (subtle decorative)
// ==========================================
function createParticles() {
    const canvas = document.createElement('canvas');
    const ctx = canvas.getContext('2d');
    const particlesBg = document.getElementById('particles-bg');

    canvas.style.width = '100%';
    canvas.style.height = '100%';
    canvas.style.position = 'absolute';
    canvas.style.top = '0';
    canvas.style.left = '0';
    particlesBg.appendChild(canvas);

    function resize() {
        canvas.width = window.innerWidth;
        canvas.height = window.innerHeight;
    }
    resize();
    window.addEventListener('resize', resize);

    const particles = [];
    const particleCount = 40;

    for (let i = 0; i < particleCount; i++) {
        particles.push({
            x: Math.random() * canvas.width,
            y: Math.random() * canvas.height,
            vx: (Math.random() - 0.5) * 0.3,
            vy: (Math.random() - 0.5) * 0.3,
            radius: Math.random() * 1.5 + 0.5,
            opacity: Math.random() * 0.15 + 0.05
        });
    }

    function animate() {
        ctx.clearRect(0, 0, canvas.width, canvas.height);

        for (const p of particles) {
            p.x += p.vx;
            p.y += p.vy;

            if (p.x < 0) p.x = canvas.width;
            if (p.x > canvas.width) p.x = 0;
            if (p.y < 0) p.y = canvas.height;
            if (p.y > canvas.height) p.y = 0;

            ctx.beginPath();
            ctx.arc(p.x, p.y, p.radius, 0, Math.PI * 2);
            ctx.fillStyle = `rgba(0, 212, 255, ${p.opacity})`;
            ctx.fill();
        }

        // Draw connections
        for (let i = 0; i < particles.length; i++) {
            for (let j = i + 1; j < particles.length; j++) {
                const dx = particles[i].x - particles[j].x;
                const dy = particles[i].y - particles[j].y;
                const dist = Math.sqrt(dx * dx + dy * dy);

                if (dist < 120) {
                    ctx.beginPath();
                    ctx.moveTo(particles[i].x, particles[i].y);
                    ctx.lineTo(particles[j].x, particles[j].y);
                    ctx.strokeStyle = `rgba(0, 212, 255, ${0.03 * (1 - dist / 120)})`;
                    ctx.lineWidth = 0.5;
                    ctx.stroke();
                }
            }
        }

        requestAnimationFrame(animate);
    }

    animate();
}

// ==========================================
// EVENT LISTENERS
// ==========================================
visualizeBtn.addEventListener('click', runVisualization);
mazeBtn.addEventListener('click', generateMaze);
clearBtn.addEventListener('click', clearBoard);
clearPathBtn.addEventListener('click', clearPath);

// Prevent context menu on grid
gridContainer.addEventListener('contextmenu', (e) => e.preventDefault());

// Handle window resize
let resizeTimeout;
window.addEventListener('resize', () => {
    clearTimeout(resizeTimeout);
    resizeTimeout = setTimeout(() => {
        if (!isRunning) {
            createGrid();
        }
    }, 300);
});

// ==========================================
// INITIALIZATION
// ==========================================
function init() {
    createGrid();
    createParticles();
    showToast('Welcome! Draw walls and pick an algorithm to start.', 'info');
}

// Start the application
document.addEventListener('DOMContentLoaded', init);
