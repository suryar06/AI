from flask import Flask, render_template, jsonify
import heapq
import random

app = Flask(__name__)

# 🔀 Demo Mazes
mazes = [
    [
        [0,0,0,0,1,0,0,0],
        [1,1,0,1,1,0,1,0],
        [0,0,0,0,0,0,1,0],
        [0,1,1,1,1,0,1,0],
        [0,0,0,0,1,0,0,0],
    ],
    [
        [0,1,0,0,0,0,1,0],
        [0,1,0,1,1,0,1,0],
        [0,0,0,1,0,0,0,0],
        [1,1,0,1,0,1,1,0],
        [0,0,0,0,0,0,0,0],
    ],
    [
        [0,0,1,0,0,0,0,0],
        [1,0,1,0,1,1,1,0],
        [0,0,0,0,0,0,1,0],
        [0,1,1,1,1,0,1,0],
        [0,0,0,0,1,0,0,0],
    ]
]

def get_random_maze():
    return random.choice(mazes)

grid = get_random_maze()
start = (0, 0)
goal = (4, 7)

# 🧠 Heuristic
def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

# 🚀 A*
def astar():
    rows, cols = len(grid), len(grid[0])
    open_set = []
    heapq.heappush(open_set, (0, start))

    came_from = {}
    g_score = {start: 0}

    while open_set:
        _, current = heapq.heappop(open_set)

        if current == goal:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            return path[::-1]

        x, y = current
        neighbors = [(x+1,y),(x-1,y),(x,y+1),(x,y-1)]

        for nx, ny in neighbors:
            if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] == 0:
                temp_g = g_score[current] + 1

                if (nx, ny) not in g_score or temp_g < g_score[(nx, ny)]:
                    g_score[(nx, ny)] = temp_g
                    f = temp_g + heuristic((nx, ny), goal)
                    heapq.heappush(open_set, (f, (nx, ny)))
                    came_from[(nx, ny)] = current

    return []

@app.route("/")
def home():
    global grid
    grid = get_random_maze()
    return render_template("index.html", grid=grid)

@app.route("/solve")
def solve():
    return jsonify(astar())

@app.route("/reset")
def reset():
    global grid
    grid = get_random_maze()
    return jsonify(grid)

if __name__ == "__main__":
    app.run(debug=True)