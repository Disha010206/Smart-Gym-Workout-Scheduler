

from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import json

app = Flask(__name__)
CORS(app)

# Load exercises data from JSON
with open('exercises.json') as f:
    exercises = json.load(f)

# Horspool's Algorithm for substring search
def horspool_search(text, pattern):
    m = len(pattern)
    n = len(text)
    if m > n:
        return False

    shift = {char: m for char in set(text)}
    for i in range(m - 1):
        shift[pattern[i]] = m - 1 - i

    i = m - 1
    while i < n:
        k = 0
        while k < m and pattern[m - 1 - k] == text[i - k]:
            k += 1
        if k == m:
            return True
        i += shift.get(text[i], m)
    return False

# Greedy algorithm to select exercises within max duration
def select_exercises(target_group, max_duration):
    selected = []
    total_time = 0
    relevant = [ex for ex in exercises if horspool_search(ex["muscle_group"].lower(), target_group.lower())]
    relevant.sort(key=lambda x: x["duration"])  # Sort by duration (shortest first)
    for ex in relevant:
        if total_time + ex["duration"] <= max_duration:
            selected.append(ex)
            total_time += ex["duration"]
    return selected

@app.route('/')
def index():
    return render_template('index.html')
@app.route("/generate-plan", methods=["POST"])
def generate_plan():
    data = request.json
    target_group = data.get("muscle_group")
    max_duration = int(data.get("max_duration", 0))

    if not target_group or not max_duration:
        return jsonify({"error": "Missing data"}), 400

    # List of all muscle groups for rotation
    muscle_groups = ["Chest", "Back", "Shoulders", "Biceps", "Triceps", "Legs", "Core", "Full Body"]

    # Rotate so the selected muscle group comes first
    start_index = muscle_groups.index(target_group) if target_group in muscle_groups else 0
    rotated = muscle_groups[start_index:] + muscle_groups[:start_index]

    plan = []
    for i in range(7):
        muscle = rotated[i % len(rotated)]
        daily_exercises = select_exercises(muscle, max_duration)
        plan.append({
            "day": i + 1,
            "muscle_group": muscle,
            "exercises": daily_exercises
        })

    return jsonify(plan)



if __name__ == "__main__":
    app.run(debug=True)

