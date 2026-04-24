"""
PPT Generator for Pathfinding Algorithm Visualizer
CSE Exploratory Course Project

This script generates a professional PowerPoint presentation
using the python-pptx library.

Usage:
    pip install python-pptx
    python create_ppt.py
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import os

# ==========================================
# COLOR PALETTE
# ==========================================
COLORS = {
    'bg_dark':      RGBColor(10, 10, 26),
    'bg_card':      RGBColor(18, 18, 48),
    'accent_cyan':  RGBColor(0, 212, 255),
    'accent_purple':RGBColor(124, 58, 237),
    'accent_blue':  RGBColor(59, 130, 246),
    'accent_green': RGBColor(16, 185, 129),
    'accent_red':   RGBColor(239, 68, 68),
    'accent_gold':  RGBColor(251, 191, 36),
    'accent_orange':RGBColor(249, 115, 22),
    'text_primary': RGBColor(232, 232, 240),
    'text_secondary':RGBColor(136, 136, 168),
    'text_muted':   RGBColor(85, 85, 112),
    'white':        RGBColor(255, 255, 255),
    'black':        RGBColor(0, 0, 0),
}

# ==========================================
# HELPER FUNCTIONS
# ==========================================
def set_slide_bg(slide, color):
    """Set the background color of a slide."""
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_text_box(slide, left, top, width, height, text, font_size=18, 
                 font_color=None, bold=False, alignment=PP_ALIGN.LEFT,
                 font_name='Calibri'):
    """Add a text box to a slide."""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = font_color or COLORS['text_primary']
    p.font.bold = bold
    p.font.name = font_name
    p.alignment = alignment
    return txBox

def add_bullet_points(slide, left, top, width, height, items, 
                      font_size=16, font_color=None, title=None,
                      title_size=22, title_color=None):
    """Add a text box with bullet points."""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    
    if title:
        p = tf.paragraphs[0]
        p.text = title
        p.font.size = Pt(title_size)
        p.font.color.rgb = title_color or COLORS['accent_cyan']
        p.font.bold = True
        p.font.name = 'Calibri'
        p.space_after = Pt(8)
    
    for i, item in enumerate(items):
        if title or i > 0:
            p = tf.add_paragraph()
        elif not title and i == 0:
            p = tf.paragraphs[0]
        
        p.text = f"  •  {item}"
        p.font.size = Pt(font_size)
        p.font.color.rgb = font_color or COLORS['text_primary']
        p.font.name = 'Calibri'
        p.space_after = Pt(6)
        p.level = 0
    
    return txBox

def add_rounded_rect(slide, left, top, width, height, fill_color, text='', 
                     font_size=14, font_color=None):
    """Add a rounded rectangle shape."""
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    shape.line.fill.background()
    
    if text:
        tf = shape.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = text
        p.font.size = Pt(font_size)
        p.font.color.rgb = font_color or COLORS['white']
        p.font.bold = True
        p.font.name = 'Calibri'
        p.alignment = PP_ALIGN.CENTER
        tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    
    return shape

def add_accent_line(slide, left, top, width, color):
    """Add a colored accent line."""
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, left, top, width, Pt(3)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    return shape

# ==========================================
# SLIDE CREATION FUNCTIONS
# ==========================================

def create_title_slide(prs):
    """Slide 1: Title Slide"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
    set_slide_bg(slide, COLORS['bg_dark'])
    
    # Decorative top bar
    add_accent_line(slide, Inches(0), Inches(0), Inches(13.33), COLORS['accent_cyan'])
    
    # Main title
    add_text_box(slide, Inches(1), Inches(2.2), Inches(11), Inches(1.2),
                 "PATHFINDING ALGORITHM", font_size=44, 
                 font_color=COLORS['white'], bold=True,
                 alignment=PP_ALIGN.CENTER)
    
    add_text_box(slide, Inches(1), Inches(3.2), Inches(11), Inches(0.8),
                 "VISUALIZER", font_size=48, 
                 font_color=COLORS['accent_cyan'], bold=True,
                 alignment=PP_ALIGN.CENTER)
    
    # Subtitle
    add_text_box(slide, Inches(2), Inches(4.3), Inches(9), Inches(0.6),
                 "An Interactive Web Application for Understanding Graph Search Algorithms",
                 font_size=18, font_color=COLORS['text_secondary'],
                 alignment=PP_ALIGN.CENTER)
    
    # Accent line
    add_accent_line(slide, Inches(5), Inches(5.1), Inches(3), COLORS['accent_purple'])
    
    # Course info
    add_text_box(slide, Inches(2), Inches(5.5), Inches(9), Inches(0.5),
                 "CSE Exploratory Course  |  Computer Science & Engineering",
                 font_size=16, font_color=COLORS['text_muted'],
                 alignment=PP_ALIGN.CENTER)
    
    # Bottom decorative bar
    add_accent_line(slide, Inches(0), Inches(7.3), Inches(13.33), COLORS['accent_purple'])


def create_agenda_slide(prs):
    """Slide 2: Agenda / Table of Contents"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, COLORS['bg_dark'])
    
    add_text_box(slide, Inches(0.8), Inches(0.5), Inches(5), Inches(0.7),
                 "AGENDA", font_size=32, font_color=COLORS['accent_cyan'], bold=True)
    add_accent_line(slide, Inches(0.8), Inches(1.15), Inches(2), COLORS['accent_cyan'])
    
    agenda_items = [
        ("01", "Introduction & Problem Statement"),
        ("02", "What is Pathfinding?"),
        ("03", "Algorithms Implemented"),
        ("04", "BFS — Breadth-First Search"),
        ("05", "DFS — Depth-First Search"),
        ("06", "Dijkstra's Algorithm"),
        ("07", "A* Search Algorithm"),
        ("08", "Algorithm Comparison"),
        ("09", "Tech Stack & Features"),
        ("10", "Live Demo"),
        ("11", "Conclusion & Future Scope"),
    ]
    
    for i, (num, title) in enumerate(agenda_items):
        y = 1.5 + i * 0.48
        # Number
        add_text_box(slide, Inches(1), Inches(y), Inches(0.6), Inches(0.4),
                     num, font_size=14, font_color=COLORS['accent_purple'], bold=True)
        # Title
        add_text_box(slide, Inches(1.7), Inches(y), Inches(8), Inches(0.4),
                     title, font_size=16, font_color=COLORS['text_primary'])


def create_introduction_slide(prs):
    """Slide 3: Introduction & Problem Statement"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, COLORS['bg_dark'])
    
    add_text_box(slide, Inches(0.8), Inches(0.5), Inches(8), Inches(0.7),
                 "INTRODUCTION", font_size=32, font_color=COLORS['accent_cyan'], bold=True)
    add_accent_line(slide, Inches(0.8), Inches(1.15), Inches(2.5), COLORS['accent_cyan'])
    
    # Problem Statement box
    add_rounded_rect(slide, Inches(0.8), Inches(1.5), Inches(11.5), Inches(1.4),
                     COLORS['bg_card'])
    add_text_box(slide, Inches(1.1), Inches(1.6), Inches(11), Inches(0.4),
                 "PROBLEM STATEMENT", font_size=14, 
                 font_color=COLORS['accent_gold'], bold=True)
    add_text_box(slide, Inches(1.1), Inches(2.0), Inches(11), Inches(0.8),
                 "Pathfinding algorithms are fundamental in computer science, yet students often struggle to "
                 "understand how they work without visual aids. This project provides an interactive visualization "
                 "tool to help learners grasp the differences between BFS, DFS, Dijkstra's, and A* algorithms.",
                 font_size=15, font_color=COLORS['text_primary'])
    
    # Key points
    add_bullet_points(slide, Inches(0.8), Inches(3.3), Inches(11.5), Inches(4),
                      [
                          "Pathfinding is used in GPS navigation, video games, robotics, and network routing",
                          "Understanding these algorithms is essential for Data Structures & Algorithms courses",
                          "Visual learning significantly improves comprehension of abstract concepts",
                          "Each algorithm has unique trade-offs in speed, memory, and optimality",
                          "This project bridges theory and practice through interactive exploration",
                      ],
                      font_size=16, title="Why This Project?",
                      title_color=COLORS['accent_green'])


def create_what_is_pathfinding_slide(prs):
    """Slide 4: What is Pathfinding?"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, COLORS['bg_dark'])
    
    add_text_box(slide, Inches(0.8), Inches(0.5), Inches(10), Inches(0.7),
                 "WHAT IS PATHFINDING?", font_size=32, 
                 font_color=COLORS['accent_cyan'], bold=True)
    add_accent_line(slide, Inches(0.8), Inches(1.15), Inches(3.5), COLORS['accent_cyan'])
    
    add_text_box(slide, Inches(0.8), Inches(1.5), Inches(11.5), Inches(1),
                 "Pathfinding is the process of finding the best route between two points in a graph, "
                 "grid, or network. It is one of the most studied problems in computer science.",
                 font_size=16, font_color=COLORS['text_primary'])
    
    # Application cards
    apps = [
        ("🗺️ GPS Navigation", "Finding shortest driving routes between locations", COLORS['accent_blue']),
        ("🎮 Video Games", "NPC movement, enemy AI, character navigation", COLORS['accent_purple']),
        ("🤖 Robotics", "Autonomous robot path planning & obstacle avoidance", COLORS['accent_green']),
        ("🌐 Networks", "Routing packets through internet infrastructure", COLORS['accent_orange']),
    ]
    
    for i, (title, desc, color) in enumerate(apps):
        x = 0.8 + (i % 2) * 6
        y = 2.8 + (i // 2) * 2.2
        
        add_rounded_rect(slide, Inches(x), Inches(y), Inches(5.5), Inches(1.8),
                        COLORS['bg_card'])
        add_text_box(slide, Inches(x + 0.3), Inches(y + 0.2), Inches(5), Inches(0.5),
                     title, font_size=18, font_color=color, bold=True)
        add_text_box(slide, Inches(x + 0.3), Inches(y + 0.8), Inches(5), Inches(0.7),
                     desc, font_size=14, font_color=COLORS['text_secondary'])


def create_algorithms_overview_slide(prs):
    """Slide 5: Algorithms Implemented"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, COLORS['bg_dark'])
    
    add_text_box(slide, Inches(0.8), Inches(0.5), Inches(10), Inches(0.7),
                 "ALGORITHMS IMPLEMENTED", font_size=32, 
                 font_color=COLORS['accent_cyan'], bold=True)
    add_accent_line(slide, Inches(0.8), Inches(1.15), Inches(4), COLORS['accent_cyan'])
    
    algorithms = [
        ("BFS", "Breadth-First Search", "Queue-based, layer-by-layer exploration", COLORS['accent_blue']),
        ("DFS", "Depth-First Search", "Stack-based, deep exploration first", COLORS['accent_purple']),
        ("DIJ", "Dijkstra's Algorithm", "Priority queue, optimal weighted paths", COLORS['accent_green']),
        ("A*", "A* Search", "Heuristic-guided, fastest optimal finder", COLORS['accent_gold']),
    ]
    
    for i, (abbr, name, desc, color) in enumerate(algorithms):
        y = 1.6 + i * 1.35
        
        # Colored badge
        add_rounded_rect(slide, Inches(0.8), Inches(y), Inches(1.2), Inches(1),
                        color, abbr, font_size=20)
        
        # Info card
        add_rounded_rect(slide, Inches(2.2), Inches(y), Inches(10), Inches(1),
                        COLORS['bg_card'])
        add_text_box(slide, Inches(2.5), Inches(y + 0.1), Inches(9), Inches(0.4),
                     name, font_size=18, font_color=COLORS['white'], bold=True)
        add_text_box(slide, Inches(2.5), Inches(y + 0.55), Inches(9), Inches(0.4),
                     desc, font_size=14, font_color=COLORS['text_secondary'])


def create_bfs_slide(prs):
    """Slide 6: BFS Deep Dive"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, COLORS['bg_dark'])
    
    add_text_box(slide, Inches(0.8), Inches(0.5), Inches(10), Inches(0.7),
                 "BREADTH-FIRST SEARCH (BFS)", font_size=32, 
                 font_color=COLORS['accent_blue'], bold=True)
    add_accent_line(slide, Inches(0.8), Inches(1.15), Inches(5), COLORS['accent_blue'])
    
    # Left column: How it works
    add_bullet_points(slide, Inches(0.8), Inches(1.5), Inches(5.8), Inches(3),
                      [
                          "Uses a Queue (FIFO) data structure",
                          "Explores all neighbors at current depth before moving deeper",
                          "Guarantees the shortest path in unweighted graphs",
                          "Visits nodes level by level (like ripples in water)",
                          "Marks nodes as visited to avoid revisiting",
                      ],
                      font_size=15, title="How It Works",
                      title_color=COLORS['accent_blue'])
    
    # Right column: Complexity
    add_rounded_rect(slide, Inches(7), Inches(1.5), Inches(5.2), Inches(3),
                     COLORS['bg_card'])
    add_text_box(slide, Inches(7.3), Inches(1.7), Inches(4.5), Inches(0.4),
                 "COMPLEXITY ANALYSIS", font_size=14, 
                 font_color=COLORS['accent_gold'], bold=True)
    
    complexities = [
        "Time Complexity: O(V + E)",
        "Space Complexity: O(V)",
        "V = Vertices, E = Edges",
        "",
        "✅ Guarantees shortest path",
        "✅ Complete (finds solution if exists)",
        "❌ Uses more memory than DFS",
    ]
    for i, text in enumerate(complexities):
        add_text_box(slide, Inches(7.3), Inches(2.2 + i * 0.35), Inches(4.5), Inches(0.35),
                     text, font_size=13, font_color=COLORS['text_primary'])
    
    # Pseudocode
    add_rounded_rect(slide, Inches(0.8), Inches(4.8), Inches(11.4), Inches(2.5),
                     COLORS['bg_card'])
    add_text_box(slide, Inches(1.1), Inches(4.9), Inches(3), Inches(0.4),
                 "PSEUDOCODE", font_size=14, font_color=COLORS['accent_cyan'], bold=True)
    
    pseudocode = (
        "function BFS(start, end):\n"
        "    queue ← [start]\n"
        "    visited ← {start}\n"
        "    while queue is not empty:\n"
        "        node ← queue.dequeue()\n"
        "        if node == end: return path\n"
        "        for each neighbor of node:\n"
        "            if neighbor not in visited and not wall:\n"
        "                visited.add(neighbor)\n"
        "                queue.enqueue(neighbor)"
    )
    add_text_box(slide, Inches(1.1), Inches(5.3), Inches(11), Inches(2),
                 pseudocode, font_size=12, font_color=COLORS['accent_green'])


def create_dfs_slide(prs):
    """Slide 7: DFS Deep Dive"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, COLORS['bg_dark'])
    
    add_text_box(slide, Inches(0.8), Inches(0.5), Inches(10), Inches(0.7),
                 "DEPTH-FIRST SEARCH (DFS)", font_size=32, 
                 font_color=COLORS['accent_purple'], bold=True)
    add_accent_line(slide, Inches(0.8), Inches(1.15), Inches(4.5), COLORS['accent_purple'])
    
    # How it works
    add_bullet_points(slide, Inches(0.8), Inches(1.5), Inches(5.8), Inches(3),
                      [
                          "Uses a Stack (LIFO) data structure",
                          "Explores as deep as possible before backtracking",
                          "Does NOT guarantee the shortest path",
                          "Memory efficient for deep graphs",
                          "Can be implemented recursively",
                      ],
                      font_size=15, title="How It Works",
                      title_color=COLORS['accent_purple'])
    
    # Complexity
    add_rounded_rect(slide, Inches(7), Inches(1.5), Inches(5.2), Inches(3),
                     COLORS['bg_card'])
    add_text_box(slide, Inches(7.3), Inches(1.7), Inches(4.5), Inches(0.4),
                 "COMPLEXITY ANALYSIS", font_size=14, 
                 font_color=COLORS['accent_gold'], bold=True)
    
    complexities = [
        "Time Complexity: O(V + E)",
        "Space Complexity: O(V)",
        "V = Vertices, E = Edges",
        "",
        "✅ Memory efficient",
        "✅ Good for maze exploration",
        "❌ Does NOT find shortest path",
    ]
    for i, text in enumerate(complexities):
        add_text_box(slide, Inches(7.3), Inches(2.2 + i * 0.35), Inches(4.5), Inches(0.35),
                     text, font_size=13, font_color=COLORS['text_primary'])
    
    # Pseudocode
    add_rounded_rect(slide, Inches(0.8), Inches(4.8), Inches(11.4), Inches(2.5),
                     COLORS['bg_card'])
    add_text_box(slide, Inches(1.1), Inches(4.9), Inches(3), Inches(0.4),
                 "PSEUDOCODE", font_size=14, font_color=COLORS['accent_cyan'], bold=True)
    
    pseudocode = (
        "function DFS(start, end):\n"
        "    stack ← [start]\n"
        "    visited ← {}\n"
        "    while stack is not empty:\n"
        "        node ← stack.pop()\n"
        "        if node in visited: continue\n"
        "        visited.add(node)\n"
        "        if node == end: return path\n"
        "        for each neighbor of node:\n"
        "            if neighbor not in visited and not wall:\n"
        "                stack.push(neighbor)"
    )
    add_text_box(slide, Inches(1.1), Inches(5.3), Inches(11), Inches(2),
                 pseudocode, font_size=12, font_color=COLORS['accent_green'])


def create_dijkstra_slide(prs):
    """Slide 8: Dijkstra's Algorithm"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, COLORS['bg_dark'])
    
    add_text_box(slide, Inches(0.8), Inches(0.5), Inches(10), Inches(0.7),
                 "DIJKSTRA'S ALGORITHM", font_size=32, 
                 font_color=COLORS['accent_green'], bold=True)
    add_accent_line(slide, Inches(0.8), Inches(1.15), Inches(4), COLORS['accent_green'])
    
    # How it works
    add_bullet_points(slide, Inches(0.8), Inches(1.5), Inches(5.8), Inches(3),
                      [
                          "Uses a Priority Queue (Min-Heap)",
                          "Explores nodes with smallest known distance first",
                          "Guarantees shortest path in weighted graphs",
                          "Invented by Edsger Dijkstra in 1956",
                          "Foundation for many routing protocols (OSPF)",
                      ],
                      font_size=15, title="How It Works",
                      title_color=COLORS['accent_green'])
    
    # Complexity
    add_rounded_rect(slide, Inches(7), Inches(1.5), Inches(5.2), Inches(3),
                     COLORS['bg_card'])
    add_text_box(slide, Inches(7.3), Inches(1.7), Inches(4.5), Inches(0.4),
                 "COMPLEXITY ANALYSIS", font_size=14, 
                 font_color=COLORS['accent_gold'], bold=True)
    
    complexities = [
        "Time: O((V + E) log V)",
        "Space: O(V)",
        "With binary heap implementation",
        "",
        "✅ Shortest path guaranteed",
        "✅ Works with weighted edges",
        "❌ Slower than A* (no heuristic)",
    ]
    for i, text in enumerate(complexities):
        add_text_box(slide, Inches(7.3), Inches(2.2 + i * 0.35), Inches(4.5), Inches(0.35),
                     text, font_size=13, font_color=COLORS['text_primary'])
    
    # Pseudocode
    add_rounded_rect(slide, Inches(0.8), Inches(4.8), Inches(11.4), Inches(2.5),
                     COLORS['bg_card'])
    add_text_box(slide, Inches(1.1), Inches(4.9), Inches(3), Inches(0.4),
                 "PSEUDOCODE", font_size=14, font_color=COLORS['accent_cyan'], bold=True)
    
    pseudocode = (
        "function Dijkstra(start, end):\n"
        "    start.distance ← 0\n"
        "    unvisited ← all nodes\n"
        "    while unvisited is not empty:\n"
        "        current ← node with min distance\n"
        "        if current == end: return path\n"
        "        for each neighbor of current:\n"
        "            newDist ← current.distance + weight\n"
        "            if newDist < neighbor.distance:\n"
        "                neighbor.distance ← newDist\n"
        "                neighbor.previous ← current"
    )
    add_text_box(slide, Inches(1.1), Inches(5.3), Inches(11), Inches(2),
                 pseudocode, font_size=12, font_color=COLORS['accent_green'])


def create_astar_slide(prs):
    """Slide 9: A* Search Algorithm"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, COLORS['bg_dark'])
    
    add_text_box(slide, Inches(0.8), Inches(0.5), Inches(10), Inches(0.7),
                 "A* SEARCH ALGORITHM", font_size=32, 
                 font_color=COLORS['accent_gold'], bold=True)
    add_accent_line(slide, Inches(0.8), Inches(1.15), Inches(4), COLORS['accent_gold'])
    
    # Key formula
    add_rounded_rect(slide, Inches(0.8), Inches(1.4), Inches(11.5), Inches(1),
                     COLORS['bg_card'])
    add_text_box(slide, Inches(1.1), Inches(1.5), Inches(11), Inches(0.8),
                 "f(n) = g(n) + h(n)     |     g(n) = cost from start     |     h(n) = heuristic estimate to end",
                 font_size=18, font_color=COLORS['accent_gold'], bold=True,
                 alignment=PP_ALIGN.CENTER)
    
    # How it works
    add_bullet_points(slide, Inches(0.8), Inches(2.6), Inches(5.8), Inches(2.5),
                      [
                          "Combines Dijkstra's with a heuristic function",
                          "Uses Manhattan distance as heuristic (grid)",
                          "Explores most promising nodes first",
                          "Guarantees shortest path with admissible heuristic",
                          "The gold standard for pathfinding",
                      ],
                      font_size=15, title="How It Works",
                      title_color=COLORS['accent_gold'])
    
    # Complexity
    add_rounded_rect(slide, Inches(7), Inches(2.6), Inches(5.2), Inches(2.5),
                     COLORS['bg_card'])
    add_text_box(slide, Inches(7.3), Inches(2.8), Inches(4.5), Inches(0.4),
                 "COMPLEXITY ANALYSIS", font_size=14, 
                 font_color=COLORS['accent_gold'], bold=True)
    
    complexities = [
        "Time: O(E log V)",
        "Space: O(V)",
        "Performance depends on heuristic",
        "",
        "✅ Fastest optimal algorithm",
        "✅ Explores fewer nodes",
        "✅ Guarantees shortest path",
    ]
    for i, text in enumerate(complexities):
        add_text_box(slide, Inches(7.3), Inches(3.3 + i * 0.35), Inches(4.5), Inches(0.35),
                     text, font_size=13, font_color=COLORS['text_primary'])
    
    # Pseudocode
    add_rounded_rect(slide, Inches(0.8), Inches(5.3), Inches(11.4), Inches(2.2),
                     COLORS['bg_card'])
    add_text_box(slide, Inches(1.1), Inches(5.4), Inches(3), Inches(0.4),
                 "PSEUDOCODE", font_size=14, font_color=COLORS['accent_cyan'], bold=True)
    
    pseudocode = (
        "function A*(start, end):\n"
        "    openSet ← [start],  closedSet ← {}\n"
        "    start.g ← 0, start.f ← heuristic(start, end)\n"
        "    while openSet is not empty:\n"
        "        current ← node with min f in openSet\n"
        "        if current == end: return path\n"
        "        for each neighbor of current:\n"
        "            tentative_g ← current.g + 1\n"
        "            if tentative_g < neighbor.g:\n"
        "                neighbor.g ← tentative_g\n"
        "                neighbor.f ← neighbor.g + heuristic(neighbor, end)"
    )
    add_text_box(slide, Inches(1.1), Inches(5.75), Inches(11), Inches(1.7),
                 pseudocode, font_size=12, font_color=COLORS['accent_green'])


def create_comparison_slide(prs):
    """Slide 10: Algorithm Comparison Table"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, COLORS['bg_dark'])
    
    add_text_box(slide, Inches(0.8), Inches(0.5), Inches(10), Inches(0.7),
                 "ALGORITHM COMPARISON", font_size=32, 
                 font_color=COLORS['accent_cyan'], bold=True)
    add_accent_line(slide, Inches(0.8), Inches(1.15), Inches(4), COLORS['accent_cyan'])
    
    # Table header
    headers = ["Feature", "BFS", "DFS", "Dijkstra's", "A*"]
    header_colors = [COLORS['text_muted'], COLORS['accent_blue'], COLORS['accent_purple'],
                     COLORS['accent_green'], COLORS['accent_gold']]
    
    col_widths = [2.5, 2.2, 2.2, 2.5, 2.5]
    x_start = 0.6
    y_header = 1.6
    
    # Header row
    add_rounded_rect(slide, Inches(x_start - 0.1), Inches(y_header - 0.1), 
                     Inches(12.1), Inches(0.55), COLORS['bg_card'])
    
    x = x_start
    for i, (header, color) in enumerate(zip(headers, header_colors)):
        add_text_box(slide, Inches(x), Inches(y_header), Inches(col_widths[i]), Inches(0.4),
                     header, font_size=14, font_color=color, bold=True,
                     alignment=PP_ALIGN.CENTER)
        x += col_widths[i]
    
    # Table data
    table_data = [
        ["Data Structure", "Queue", "Stack", "Priority Queue", "Priority Queue"],
        ["Shortest Path?", "✅ Yes", "❌ No", "✅ Yes", "✅ Yes"],
        ["Weighted Graphs?", "❌ No", "❌ No", "✅ Yes", "✅ Yes"],
        ["Uses Heuristic?", "❌ No", "❌ No", "❌ No", "✅ Yes"],
        ["Time Complexity", "O(V+E)", "O(V+E)", "O((V+E)logV)", "O(E logV)"],
        ["Space Complexity", "O(V)", "O(V)", "O(V)", "O(V)"],
        ["Best For", "Unweighted", "Maze solving", "Weighted", "General use"],
        ["Speed (Practice)", "Fast", "Fast", "Medium", "Fastest"],
    ]
    
    for row_idx, row in enumerate(table_data):
        y = y_header + 0.6 + row_idx * 0.58
        
        # Alternate row background
        if row_idx % 2 == 0:
            add_rounded_rect(slide, Inches(x_start - 0.1), Inches(y - 0.05),
                           Inches(12.1), Inches(0.5), RGBColor(14, 14, 38))
        
        x = x_start
        for col_idx, cell in enumerate(row):
            color = COLORS['text_secondary'] if col_idx == 0 else COLORS['text_primary']
            if col_idx == 0:
                bold = True
                color = COLORS['text_secondary']
            else:
                bold = False
            
            add_text_box(slide, Inches(x), Inches(y), Inches(col_widths[col_idx]), Inches(0.4),
                         cell, font_size=12, font_color=color, bold=bold,
                         alignment=PP_ALIGN.CENTER)
            x += col_widths[col_idx]


def create_tech_stack_slide(prs):
    """Slide 11: Tech Stack & Features"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, COLORS['bg_dark'])
    
    add_text_box(slide, Inches(0.8), Inches(0.5), Inches(10), Inches(0.7),
                 "TECH STACK & FEATURES", font_size=32, 
                 font_color=COLORS['accent_cyan'], bold=True)
    add_accent_line(slide, Inches(0.8), Inches(1.15), Inches(4), COLORS['accent_cyan'])
    
    # Tech stack cards
    tech = [
        ("HTML5", "Structure & Semantic Markup", COLORS['accent_orange']),
        ("CSS3", "Animations, Glassmorphism, Dark Theme", COLORS['accent_blue']),
        ("JavaScript", "Algorithms, DOM, Canvas, Events", COLORS['accent_gold']),
    ]
    
    for i, (name, desc, color) in enumerate(tech):
        x = 0.8 + i * 4.1
        add_rounded_rect(slide, Inches(x), Inches(1.5), Inches(3.7), Inches(1.4),
                        COLORS['bg_card'])
        add_text_box(slide, Inches(x + 0.3), Inches(1.7), Inches(3.2), Inches(0.4),
                     name, font_size=22, font_color=color, bold=True,
                     alignment=PP_ALIGN.CENTER)
        add_text_box(slide, Inches(x + 0.3), Inches(2.2), Inches(3.2), Inches(0.6),
                     desc, font_size=12, font_color=COLORS['text_secondary'],
                     alignment=PP_ALIGN.CENTER)
    
    # Features
    features_left = [
        "Interactive grid with click-to-draw walls",
        "Draggable start and end nodes",
        "4 pathfinding algorithms",
        "3 maze generation patterns",
        "Adjustable animation speed",
    ]
    
    features_right = [
        "Real-time statistics display",
        "Beautiful wave-like node animations",
        "Responsive design (mobile friendly)",
        "Floating particle background effects",
        "Toast notification system",
    ]
    
    add_bullet_points(slide, Inches(0.8), Inches(3.3), Inches(5.8), Inches(4),
                      features_left, font_size=15, title="Key Features",
                      title_color=COLORS['accent_green'])
    
    add_bullet_points(slide, Inches(6.8), Inches(3.3), Inches(5.8), Inches(4),
                      features_right, font_size=15, title="UI/UX Highlights",
                      title_color=COLORS['accent_purple'])


def create_demo_slide(prs):
    """Slide 12: Live Demo"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, COLORS['bg_dark'])
    
    add_text_box(slide, Inches(1), Inches(2), Inches(11), Inches(1),
                 "LIVE DEMO", font_size=48, font_color=COLORS['accent_cyan'], bold=True,
                 alignment=PP_ALIGN.CENTER)
    
    add_accent_line(slide, Inches(5), Inches(3.1), Inches(3), COLORS['accent_purple'])
    
    add_text_box(slide, Inches(2), Inches(3.5), Inches(9), Inches(0.6),
                 "Open index.html in a web browser to see the visualizer in action",
                 font_size=18, font_color=COLORS['text_secondary'],
                 alignment=PP_ALIGN.CENTER)
    
    # Demo steps
    steps = [
        "1.  Draw walls by clicking and dragging on the grid",
        "2.  Select an algorithm from the dropdown menu",
        "3.  Click 'Visualize' to watch the algorithm explore",
        "4.  Compare how different algorithms find the path",
        "5.  Try different maze patterns and observe the behavior",
    ]
    
    for i, step in enumerate(steps):
        add_text_box(slide, Inches(3), Inches(4.3 + i * 0.45), Inches(7), Inches(0.4),
                     step, font_size=16, font_color=COLORS['text_primary'])


def create_conclusion_slide(prs):
    """Slide 13: Conclusion & Future Scope"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, COLORS['bg_dark'])
    
    add_text_box(slide, Inches(0.8), Inches(0.5), Inches(10), Inches(0.7),
                 "CONCLUSION & FUTURE SCOPE", font_size=32, 
                 font_color=COLORS['accent_cyan'], bold=True)
    add_accent_line(slide, Inches(0.8), Inches(1.15), Inches(5), COLORS['accent_cyan'])
    
    # Conclusion
    add_bullet_points(slide, Inches(0.8), Inches(1.5), Inches(11.5), Inches(2.5),
                      [
                          "Successfully implemented 4 core pathfinding algorithms with interactive visualization",
                          "Demonstrated the differences in exploration patterns and optimality guarantees",
                          "A* proved to be the most efficient for grid-based pathfinding",
                          "BFS guarantees shortest path while DFS is more memory-efficient",
                          "Visual learning aids significantly improve algorithmic understanding",
                      ],
                      font_size=15, title="Key Takeaways",
                      title_color=COLORS['accent_green'])
    
    # Future scope
    add_bullet_points(slide, Inches(0.8), Inches(4.2), Inches(11.5), Inches(2.5),
                      [
                          "Add weighted edges for more realistic Dijkstra's and A* demonstrations",
                          "Implement additional algorithms: Bellman-Ford, Floyd-Warshall, Jump Point Search",
                          "Add step-by-step mode with explanation tooltips for each move",
                          "Support for custom graph structures (not just grids)",
                          "Export visualization as GIF or video for educational materials",
                      ],
                      font_size=15, title="Future Enhancements",
                      title_color=COLORS['accent_purple'])


def create_thank_you_slide(prs):
    """Slide 14: Thank You"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, COLORS['bg_dark'])
    
    add_accent_line(slide, Inches(0), Inches(0), Inches(13.33), COLORS['accent_cyan'])
    
    add_text_box(slide, Inches(1), Inches(2.5), Inches(11), Inches(1),
                 "THANK YOU", font_size=56, font_color=COLORS['white'], bold=True,
                 alignment=PP_ALIGN.CENTER)
    
    add_accent_line(slide, Inches(5), Inches(3.6), Inches(3), COLORS['accent_purple'])
    
    add_text_box(slide, Inches(2), Inches(4), Inches(9), Inches(0.6),
                 "Questions & Discussion", font_size=24, 
                 font_color=COLORS['accent_cyan'],
                 alignment=PP_ALIGN.CENTER)
    
    add_text_box(slide, Inches(2), Inches(4.8), Inches(9), Inches(0.6),
                 "Pathfinding Algorithm Visualizer — CSE Exploratory Course Project",
                 font_size=14, font_color=COLORS['text_muted'],
                 alignment=PP_ALIGN.CENTER)
    
    add_accent_line(slide, Inches(0), Inches(7.3), Inches(13.33), COLORS['accent_purple'])


# ==========================================
# MAIN: Generate the Presentation
# ==========================================
def main():
    print("🎨 Creating Pathfinding Algorithm Visualizer Presentation...")
    print("=" * 55)
    
    # Create presentation with 16:9 aspect ratio
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    
    # Create all slides
    slides = [
        ("Title Slide", create_title_slide),
        ("Agenda", create_agenda_slide),
        ("Introduction", create_introduction_slide),
        ("What is Pathfinding?", create_what_is_pathfinding_slide),
        ("Algorithms Overview", create_algorithms_overview_slide),
        ("BFS Deep Dive", create_bfs_slide),
        ("DFS Deep Dive", create_dfs_slide),
        ("Dijkstra's Algorithm", create_dijkstra_slide),
        ("A* Search Algorithm", create_astar_slide),
        ("Algorithm Comparison", create_comparison_slide),
        ("Tech Stack & Features", create_tech_stack_slide),
        ("Live Demo", create_demo_slide),
        ("Conclusion & Future Scope", create_conclusion_slide),
        ("Thank You", create_thank_you_slide),
    ]
    
    for i, (name, func) in enumerate(slides, 1):
        print(f"  📄 Slide {i:2d}: {name}")
        func(prs)
    
    # Save the presentation
    output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 
                                'Pathfinding_Algorithm_Visualizer.pptx')
    prs.save(output_path)
    
    print("=" * 55)
    print(f"✅ Presentation saved: {output_path}")
    print(f"📊 Total slides: {len(slides)}")
    print(f"📐 Format: 16:9 Widescreen")
    print("\n💡 Open the .pptx file in PowerPoint or Google Slides!")


if __name__ == '__main__':
    main()
