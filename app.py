from flask import Flask, render_template_string, request

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>HealthTrack Wellness Planner</title>
    <style>
        :root {
            --ink: #10201e;
            --mint: #21c58e;
            --gold: #ffb703;
            --blue: #3a86ff;
            --red: #e63946;
            --paper: #ffffff;
        }

        * {
            box-sizing: border-box;
        }

        body {
            margin: 0;
            min-height: 100vh;
            font-family: Arial, sans-serif;
            background:
                linear-gradient(rgba(7, 31, 38, 0.75), rgba(7, 31, 38, 0.76)),
                url("https://images.unsplash.com/photo-1490645935967-10de6ba17061?auto=format&fit=crop&w=1600&q=80");
            background-size: cover;
            background-position: center;
            color: #f7fbfb;
        }

        header {
            padding: 34px 18px;
            text-align: center;
            background: rgba(0, 0, 0, 0.32);
        }

        header h1 {
            margin: 0;
            font-size: clamp(30px, 5vw, 46px);
            letter-spacing: 0;
        }

        header p {
            margin: 10px auto 0;
            max-width: 680px;
            color: #d6eeee;
            line-height: 1.5;
        }

        .container {
            width: min(1100px, calc(100% - 32px));
            margin: 32px auto;
        }

        .form-box {
            background: rgba(255, 255, 255, 0.15);
            backdrop-filter: blur(12px);
            padding: 24px;
            border: 1px solid rgba(255, 255, 255, 0.2);
            border-radius: 8px;
            margin-bottom: 28px;
        }

        .grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
            gap: 16px;
        }

        label {
            display: block;
            margin-bottom: 7px;
            font-weight: bold;
        }

        input,
        select {
            width: 100%;
            min-height: 44px;
            padding: 11px;
            border: 1px solid transparent;
            border-radius: 6px;
            font: inherit;
        }

        input:focus,
        select:focus {
            outline: 3px solid rgba(33, 197, 142, 0.35);
            border-color: var(--mint);
        }

        button {
            margin-top: 18px;
            min-height: 46px;
            padding: 13px 22px;
            border: none;
            border-radius: 6px;
            background: var(--mint);
            color: #06251b;
            font-weight: bold;
            cursor: pointer;
        }

        button:hover {
            background: #39e0aa;
        }

        .cards {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
            gap: 18px;
        }

        .card {
            min-height: 310px;
            padding: 22px;
            border-radius: 8px;
            color: var(--ink);
            background: var(--paper);
            box-shadow: 0 18px 45px rgba(0, 0, 0, 0.16);
        }

        .card h2 {
            margin-top: 0;
            font-size: 24px;
        }

        .health {
            border-top: 7px solid var(--mint);
        }

        .diet {
            border-top: 7px solid var(--gold);
        }

        .exercise {
            border-top: 7px solid var(--blue);
        }

        .bmi-tag {
            display: inline-block;
            padding: 8px 12px;
            border-radius: 20px;
            font-weight: bold;
            color: #fff;
        }

        .underweight { background: var(--blue); }
        .normal { background: var(--mint); }
        .overweight { background: var(--gold); color: #222; }
        .obese { background: var(--red); }

        ul {
            padding-left: 20px;
            line-height: 1.55;
        }

        footer {
            text-align: center;
            padding: 18px;
            background: rgba(0, 0, 0, 0.35);
            color: #cce4e4;
            font-size: 14px;
        }
    </style>
</head>
<body>
    <header>
        <h1>HealthTrack Wellness Planner</h1>
        <p>Track your BMI, understand your health category, and get a simple diet and exercise plan.</p>
    </header>

    <main class="container">
        <section class="form-box" aria-label="Health details form">
            <form method="POST">
                <div class="grid">
                    <div>
                        <label for="age">Age</label>
                        <input id="age" type="number" name="age" min="1" max="120" required>
                    </div>

                    <div>
                        <label for="weight">Weight in kg</label>
                        <input id="weight" type="number" step="0.1" min="1" name="weight" required>
                    </div>

                    <div>
                        <label for="height">Height in cm</label>
                        <input id="height" type="number" step="0.1" min="30" name="height" required>
                    </div>

                    <div>
                        <label for="goal">Goal</label>
                        <select id="goal" name="goal">
                            <option value="lose">Weight Loss</option>
                            <option value="maintain">Maintain Fitness</option>
                            <option value="gain">Muscle Gain</option>
                        </select>
                    </div>

                    <div>
                        <label for="activity">Activity Level</label>
                        <select id="activity" name="activity">
                            <option value="low">Low</option>
                            <option value="medium">Medium</option>
                            <option value="high">High</option>
                        </select>
                    </div>
                </div>

                <button type="submit">Generate Health Plan</button>
            </form>
        </section>

        {% if result %}
        <section class="cards" aria-label="Generated health plan">
            <article class="card health">
                <h2>Health Category</h2>
                <p><strong>BMI:</strong> {{ result.bmi }}</p>
                <p><span class="bmi-tag {{ result.css_class }}">{{ result.category }}</span></p>
                <p>{{ result.health_message }}</p>
            </article>

            <article class="card diet">
                <h2>Diet Plan</h2>
                <ul>
                    {% for item in result.diet %}
                    <li>{{ item }}</li>
                    {% endfor %}
                </ul>
            </article>

            <article class="card exercise">
                <h2>Exercise Routine</h2>
                <ul>
                    {% for item in result.exercise %}
                    <li>{{ item }}</li>
                    {% endfor %}
                </ul>
            </article>
        </section>
        {% endif %}
    </main>

    <footer>
        This tool provides general wellness suggestions only. Consult a doctor or dietitian for medical advice.
    </footer>
</body>
</html>
"""


def get_bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight", "underweight", "Focus on healthy calorie intake and strength training."
    if bmi < 25:
        return "Normal", "normal", "Great range. Maintain balanced meals and regular activity."
    if bmi < 30:
        return "Overweight", "overweight", "Focus on steady activity, portion control, and whole foods."
    return "Obese", "obese", "Consider a structured health plan and professional medical guidance."


def get_diet_plan(goal):
    if goal == "lose":
        return [
            "Breakfast: Oats, fruit, and boiled eggs or yogurt",
            "Lunch: Brown rice or roti with vegetables and lean protein",
            "Snack: Nuts, sprouts, or fruit",
            "Dinner: Soup, salad, grilled paneer, fish, chicken, or legumes",
            "Avoid sugary drinks, fried foods, and late-night heavy meals",
        ]

    if goal == "gain":
        return [
            "Breakfast: Eggs or paneer with whole-grain toast and banana",
            "Lunch: Rice or roti with dal, vegetables, and protein",
            "Snack: Peanut butter sandwich, smoothie, or nuts",
            "Dinner: Protein-rich meal with complex carbs",
            "Add healthy calories from milk, nuts, seeds, and pulses",
        ]

    return [
        "Breakfast: Balanced meal with protein, carbs, and fruit",
        "Lunch: Vegetables, grains, dal, eggs, paneer, or lean meat",
        "Snack: Fruit, yogurt, nuts, or roasted chana",
        "Dinner: Light meal with vegetables and protein",
        "Drink enough water and keep meals consistent",
    ]


def get_exercise_plan(goal, activity):
    if goal == "lose":
        routine = [
            "Brisk walking or cycling: 30-45 minutes",
            "Bodyweight squats: 3 sets of 12",
            "Push-ups or wall push-ups: 3 sets of 10",
            "Plank: 3 rounds of 30 seconds",
            "Stretching: 8-10 minutes",
        ]
    elif goal == "gain":
        routine = [
            "Strength training: 4 days per week",
            "Squats, lunges, push-ups, rows, and shoulder presses",
            "Core workout: 10 minutes",
            "Light cardio: 15-20 minutes twice a week",
            "Rest and recovery: at least 1-2 days per week",
        ]
    else:
        routine = [
            "Walking, jogging, or cycling: 30 minutes",
            "Strength training: 3 days per week",
            "Yoga or mobility work: 2 days per week",
            "Core exercises: 10 minutes",
            "Stretching after every workout",
        ]

    if activity == "low":
        routine.append("Start slowly and increase intensity every 2 weeks.")
    elif activity == "high":
        routine.append("Add interval training or heavier resistance if recovery is good.")

    return routine


@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        weight = float(request.form["weight"])
        height_cm = float(request.form["height"])
        goal = request.form["goal"]
        activity = request.form["activity"]

        height_m = height_cm / 100
        bmi = weight / (height_m ** 2)
        category, css_class, health_message = get_bmi_category(bmi)

        result = {
            "bmi": round(bmi, 2),
            "category": category,
            "css_class": css_class,
            "health_message": health_message,
            "diet": get_diet_plan(goal),
            "exercise": get_exercise_plan(goal, activity),
        }

    return render_template_string(HTML, result=result)


if __name__ == "__main__":
    app.run(debug=True)
