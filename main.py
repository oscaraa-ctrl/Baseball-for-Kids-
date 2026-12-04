
from bakery import assert_equal
from drafter import *
from dataclasses import dataclass, field
import random


# Give every page a consistent baseball-inspired design.
# The fonts have local fallbacks in case Google Fonts cannot load.
set_website_style("retro")
add_website_css("""
@import url('https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700;800&family=Nunito:wght@400;600;700;800&display=swap');

body {
    background-color: #f3f0e6;
    color: #202b24;
    font-family: 'Nunito', 'Trebuchet MS', sans-serif;
}

h1, h2, h3 {
    color: #174c35;
    font-family: 'Barlow Condensed', 'Arial Narrow', sans-serif;
    font-weight: 800;
    letter-spacing: 1px;
    text-transform: uppercase;
}

button {
    background-color: #176b43;
    border: 2px solid #104b30;
    border-radius: 8px;
    color: white;
    font-family: 'Nunito', 'Trebuchet MS', sans-serif;
    font-size: 16px;
    font-weight: 800;
    padding: 9px 16px;
    margin: 5px 3px;
}

button:hover {
    background-color: #218653;
}

input, select {
    background-color: #fffdf7;
    border: 2px solid #9aa99c;
    border-radius: 6px;
    color: #202b24;
    font-family: 'Nunito', 'Trebuchet MS', sans-serif;
    padding: 8px;
}

table {
    border-collapse: collapse;
    border: 3px solid #183d2d;
    border-radius: 8px;
    margin: 10px 0;
    overflow: hidden;
}

th {
    background-color: #174c35;
    color: white;
    font-family: 'Barlow Condensed', 'Arial Narrow', sans-serif;
    font-size: 16px;
    letter-spacing: 1px;
}

td {
    background-color: #fffdf7;
    border: 1px solid #c7d2c8;
    color: #202b24;
    padding: 7px;
    font-weight: 700;
}

hr {
    border: 0;
    border-top: 2px solid #d2b98b;
}

/* Force readable dark text on the warm-white page background.
   The retro theme can otherwise apply white text to small text elements. */
body, body p, body li, body label, body small, body span,
body div, body section, body article, body main, body td,
body a, body blockquote {
    color: #202b24 !important;
}

/* Keep intentional light text on dark UI elements. */
button, button * {
    color: #ffffff !important;
}
th, th * {
    color: #ffffff !important;
}
h1, h2, h3, h4, h5, h6 {
    color: #174c35 !important;
}
input, select, textarea {
    color: #202b24 !important;
}
""")


# SECOND DATACLASS
@dataclass
class AtBatters:
    pitch_location: str
    grid_location: str
    ball_speed: float
    runs_at_bat: int
    result: str
    distance: int


# STATE DATACLASS
@dataclass
class State:
    batting_player: list[AtBatters]
    total_score: int
    batter_eye_focus: int
    bat_strength: int
    bat_type: str
    pitcher_strength: float
    current_inning: int
    pitch_location: str
    target_row: int
    target_col: int
    misses: int
    batter_name: str = "Player 1"
    outs: int = 0
    inning_scores: list[int] = field(default_factory=lambda: [0] * 9)
    total_runs: int = 0
    inning_runs: list[int] = field(default_factory=lambda: [0] * 9)


# ROUTE 1: START PAGE
@route
def index(state: State) -> Page:
    """Introduces the game and displays the starting page."""
    return Page(state, [
        Header("⚾ BASEBALL 4 KIDZ ⚾", style_color="#b3262d", style_font_size="42px"),
        Header("THE BASEBALL SIMULATOR", style_color="#174c35", style_font_size="26px"),
        "Welcome to BASEBALL 4 KIDZ!",
        "",
        "Build your player.",
        "Customize your equipment.",
        "Face the pitcher.",
        "Swing for the fences!",
        "",
        "Choose your strategy and try to score big.",
        "",
        Button("⚾ START GAME ⚾", "batter_custom",
               style_background_color="#1B7A3A",
               style_color="white")
    ])


# ROUTE 2: BATTER CUSTOMIZATION
@route
def batter_custom(state: State) -> Page:
    """Allows the user to name and customize the next batter."""
    return Page(state, [
        Header("⚾ CREATE YOUR BATTER ⚾"),
        "Customize your player's abilities.",
        "",
        Header("BATTER NAME"),
        "Enter the name of your batter:",
        TextBox("batter_name", state.batter_name, "text"),
        "",
        Header("BATTER STRENGTH"),
        "Choose a strength between 1 and 1000:",
        TextBox("batter_strength", state.bat_strength, "number"),
        "",
        Header("EYE FOCUS"),
        "Choose an eye focus between 1 and 100:",
        TextBox("batter_eye_focus", state.batter_eye_focus, "number"),
        "",
        Button("Continue", "save_batter")
    ])

# ROUTE 3: SAVE BATTER INFORMATION
@route
def save_batter(state: State, batter_strength: int,
                batter_eye_focus: int, batter_name: str = "Player") -> Page:
    """Saves the batter's stats and limits them to their valid ranges."""

    if batter_strength > 1000:
        batter_strength = 1000

    if batter_strength < 1:
        batter_strength = 1

    if batter_eye_focus > 100:
        batter_eye_focus = 100

    if batter_eye_focus < 1:
        batter_eye_focus = 1

    state.bat_strength = batter_strength
    state.batter_eye_focus = batter_eye_focus
    if batter_name.strip() != "":
        state.batter_name = batter_name.strip()

    return bat_custom(state)


# ROUTE 4: BAT CUSTOMIZATION
@route
def bat_custom(state: State) -> Page:
    """Allows the player to choose between wood, metal, and paper bats."""
    return Page(state, [
        Header("⚾ CHOOSE YOUR BAT ⚾"),
        "Each material changes how much energy is transferred to the baseball.",
        "",
        Header("BAT OPTIONS"),
        "WOOD",
        "Standard power.",
        "",
        "METAL",
        "Increased power.",
        "",
        "PAPER",
        "Reduced power.",
        "",
        Header("SELECT YOUR BAT"),
        SelectBox("bat_type", ["wood", "metal", "paper"], state.bat_type),
        "",
        Button("Continue", "save_bat")
    ])

# ROUTE 5: SAVE BAT INFORMATION
@route
def save_bat(state: State, bat_type: str) -> Page:
    """Saves the selected bat type and moves to pitcher customization."""
    state.bat_type = bat_type
    return pitcher_custom(state)


# ROUTE 6: PITCHER CUSTOMIZATION
@route
def pitcher_custom(state: State) -> Page:
    """Allows the player to enter the pitcher's throwing speed."""
    return Page(state, [
        Header("⚾ CHOOSE YOUR PITCHER ⚾"),
        "How fast will the pitcher throw?",
        "",
        Header("PITCH SPEED"),
        "Enter a speed between 1 and 105.8 mph:",
        TextBox("pitcher_speed", state.pitcher_strength, "number"),
        "",
        "A faster pitch can make hitting more challenging.",
        "",
        Button("Start Batting!", "save_pitcher")
    ])

# ROUTE 7: SAVE PITCHER INFORMATION
@route
def save_pitcher(state: State, pitcher_speed: float) -> Page:
    """Saves the pitcher's speed if it is within the valid range."""

    if pitcher_speed >= 105.8:
        return Page(state, [
            Header("PITCH TOO FAST!"),
            "Pitch must be lower than 105.8 mph.",
            "",
            Header("PITCH SPEED"),
            "Enter a lower speed:",
            TextBox("pitcher_speed", pitcher_speed, "number"),
            Button("Try Again", "save_pitcher")
        ])

    if pitcher_speed < 1:
        return Page(state, [
            Header("INVALID PITCH"),
            "Pitch speed must be at least 1 mph.",
            "",
            Header("PITCH SPEED"),
            "Enter a valid speed:",
            TextBox("pitcher_speed", pitcher_speed, "number"),
            Button("Try Again", "save_pitcher")
        ])

    state.pitcher_strength = pitcher_speed

    return actual_batting(state)


def make_scoreboard(state: State) -> list:
    """Builds an electronic scoreboard showing runs by inning."""
    ball_lights = "⚫ ⚫ ⚫ ⚫"
    strike_count = min(state.misses, 3)
    out_count = min(state.outs, 3)
    strike_lights = " ".join(["🔴"] * strike_count + ["⚫"] * (3 - strike_count))
    out_lights = " ".join(["🔴"] * out_count + ["⚫"] * (3 - out_count))

    header_row = ["BALL", "STRIKE", "OUT"]
    header_row.extend([str(inning) for inning in range(1, 10)])
    header_row.append("TOTAL RUNS")

    guest_row = ["GUEST", ball_lights, strike_lights, out_lights]
    home_row = ["HOME", "⚫ ⚫ ⚫ ⚫", "⚫ ⚫ ⚫", "⚫ ⚫ ⚫"]

    for inning in range(9):
        guest_row.append("🔴 " + str(state.inning_runs[inning]))
        home_row.append("⚫ 0")

    guest_row.append("🔴 " + str(state.total_runs))
    home_row.append("⚫ 0")

    return [
        Header("⚾ ELECTRONIC SCOREBOARD — RUNS ⚾", style_color="#b3262d"),
        Table([header_row, guest_row, home_row], style_background_color="#17251d", style_color="#f7f2df", style_border="3px solid #b3262d")
    ]


# ROUTE 8: CREATE THE 10x10 GRID
@route
def actual_batting(state: State) -> Page:
    """Creates a 10x10 grid with a randomly positioned green 3x3 hitting zone."""

    state.target_row = random.randint(0, 7)
    state.target_col = random.randint(0, 7)

    grid = []

    for row in range(10):
        grid_row = []

        for col in range(10):

            if (state.target_row <= row < state.target_row + 3
                    and state.target_col <= col < state.target_col + 3):

                cell_color = "#238B45"

            else:
                cell_color = "#E8F0E8"

            cell = Button(
                " ",
                "final_score",
                arguments=[
                    ("selected_row", row),
                    ("selected_col", col)
                ],
                style_background_color=cell_color,
                style_width="35px",
                style_height="35px",
                style_padding="0px",
                style_border="1px solid black"
            )

            grid_row.append(cell)

        grid.append(grid_row)

    page_content = [
        Header("⚾ STEP UP TO THE PLATE! ⚾", style_color="#b3262d"),
        "",
        "Select ONE square in the batting zone.",
        "🟩 Green = Hitting Zone",
        "⬜ Gray = Outside the Hitting Zone",
        "",
        "Misses this inning: " + str(state.misses) + " of 3",
        "",
        Header("THE STRIKE ZONE"),
        Table(grid),
        "",
        "Tip: Aim for the green squares to make contact!",
        "A swing can still miss, even inside the green zone.",
        "Every 4 runs earned converts into 1 point."
    ]
    page_content[1:1] = make_scoreboard(state)
    page_content.insert(3, "Batter at the plate: " + state.batter_name)
    return Page(state, page_content)


# ROUTE 9: CALCULATE THE BATTING RESULTS
@route
def final_score(state: State, selected_row: int,
                selected_col: int) -> Page:
    """Calculates batting results using the selected square, bat type,
    batter strength, eye focus, and pitch speed. Tracks score and misses."""

    # Describe the selected square
    grid_location = (
        "Row " + str(selected_row + 1) +
        ", Column " + str(selected_col + 1)
    )

    # Check whether the selected square is inside the green zone
    inside_green_zone = (
        state.target_row <= selected_row < state.target_row + 3
        and state.target_col <= selected_col < state.target_col + 3
    )

    # Even a well-aimed swing can miss. Faster pitches and later innings
    # increase the chance of a miss; better eye focus reduces it.
    miss_chance = int(
        12 + (state.pitcher_strength * 0.15)
        + ((state.current_inning - 1) * 3)
        - (state.batter_eye_focus * 0.08)
    )
    if miss_chance < 5:
        miss_chance = 5
    if miss_chance > 45:
        miss_chance = 45

    contact = inside_green_zone and random.randint(1, 100) > miss_chance

    # Default values
    distance = 0
    runs = 0

    if contact:

        # Bat material multiplier
        if state.bat_type == "metal":
            bat_multiplier = 1.15

        elif state.bat_type == "paper":
            bat_multiplier = 0.45

        else:
            bat_multiplier = 1.0

        # Eye focus multiplier
        focus_multiplier = 0.8 + (state.batter_eye_focus / 500)

        # Calculate distance from the center of the green zone
        row_difference = abs(
            selected_row - (state.target_row + 1)
        )

        col_difference = abs(
            selected_col - (state.target_col + 1)
        )

        if row_difference == 0 and col_difference == 0:
            location_multiplier = 1.0

        elif row_difference == 1 and col_difference == 1:
            location_multiplier = 0.75

        else:
            location_multiplier = 0.85

        # Later innings become harder: each inning reduces distance by 8%.
        # The multiplier bottoms out at 0.40 so the game stays playable.
        inning_multiplier = 1.0 - ((state.current_inning - 1) * 0.08)
        if inning_multiplier < 0.40:
            inning_multiplier = 0.40

        # Calculate how far the ball travels, including inning difficulty.
        distance = int(
            state.bat_strength *
            0.45 *
            bat_multiplier *
            focus_multiplier *
            location_multiplier *
            inning_multiplier
        )

        # Determine the type of hit from the vertical contact point.
        # Hitting the bottom of the ball sends it upward (fly ball).
        # Hitting the top of the ball sends it downward (ground ball).
        if selected_row == state.target_row:
            hit_type = "Ground Ball"
        elif selected_row == state.target_row + 2:
            hit_type = "Fly Ball"
        else:
            hit_type = "Line Drive"

        # Distance sets a range, then chance randomizes the runs earned.
        # Four accumulated runs convert into one point on the scoreboard.
        if distance < 50:
            result = "Weak " + hit_type
            runs = random.randint(0, 1)
        elif distance < 150:
            result = hit_type
            runs = random.randint(0, 2)
        elif distance < 250:
            result = "Strong " + hit_type
            runs = random.randint(0, 3)
        elif distance < 350:
            result = "Deep " + hit_type
            runs = random.randint(1, 4)
        else:
            result = "HOME RUN!"
            runs = random.randint(2, 5)

    else:
        # A miss increases the miss counter
        if inside_green_zone:
            result = "SWING AND MISS!"
        else:
            result = "MISSED BALL!"
        state.misses += 1
        if state.misses == 3:
            state.outs += 1

    # Save this attempt in the batting history
    attempt = AtBatters(
        "Random hitting zone",
        grid_location,
        state.pitcher_strength,
        runs,
        result,
        distance
    )

    state.batting_player.append(attempt)

    # Track runs, then award one point for every four runs accumulated.
    state.total_runs += runs
    state.total_score = state.total_runs // 4
    if 1 <= state.current_inning <= 9:
        state.inning_runs[state.current_inning - 1] += runs
        state.inning_scores[state.current_inning - 1] = (
            state.inning_runs[state.current_inning - 1] // 4
        )

    # Display batting history
    history_lines = []
    attempt_number = 0

    for previous_attempt in state.batting_player:
        attempt_number += 1
        history_lines.append(
            "Attempt " + str(attempt_number) +
            ": " + previous_attempt.result +
            " — " + str(previous_attempt.distance) +
            " feet — " + str(previous_attempt.runs_at_bat) +
            " runs."
        )

    # Common results page content
    page_content = [
        Header("⚾ BATTING RESULTS ⚾", style_color="#b3262d"),
        "",
        "Batter:",
        state.batter_name,
        "",
        "Your selection:",
        grid_location + ".",
        "",
        "Pitch speed:",
        str(state.pitcher_strength) + " mph.",
        "",
        Header(result),
        "Distance:",
        str(distance) + " feet.",
        "Runs earned:",
        str(runs) + ".",
        "Total runs:",
        str(state.total_runs) + ".",
        "Points earned (1 point per 4 runs):",
        str(state.total_score) + ".",
        "",
        "Misses this inning:",
        str(state.misses) + " of 3.",
        "",
        Header("BATTING HISTORY"),
        ""
    ]

    # Show the electronic scoreboard instead of a field simulation.
    page_content[1:1] = make_scoreboard(state)

    # Display each batting-history entry on its own line.
    page_content.extend(history_lines)
    page_content.append("")

    # Show different buttons depending on the number of misses.
    if state.misses < 3:

        page_content.append(
            Button("Swing Again", "actual_batting")
        )

    else:

        page_content.append(
            Header("THREE STRIKES! BATTER OUT!")
        )

        page_content.append(
            Button("⚾ CHANGE BATTER", "change_batter",
                   style_background_color="#1B7A3A",
                   style_color="white")
        )

        page_content.append(
            Button("Next Inning", "one_more_inning")
        )

        page_content.append(
            Button("Finish Game", "finish_game")
        )

    page_content.append(
        Button("↻ RESTART GAME", "restart",
               style_background_color="#1B7A3A",
               style_color="white")
    )

    return Page(state, page_content)


# ROUTE 10: CHANGE BATTER
@route
def change_batter(state: State) -> Page:
    """Starts batter customization after a strikeout without ending the inning."""
    state.misses = 0
    return batter_custom(state)


# ROUTE 11: NEXT INNING
@route
def one_more_inning(state: State) -> Page:
    """Increases the inning, resets misses, and returns to batting."""

    state.current_inning += 1
    state.misses = 0
    state.outs = 0

    return actual_batting(state)


# ROUTE 12: FINISH GAME
@route
def finish_game(state: State) -> Page:
    """Displays the final score, innings played, and total swings."""

    return Page(state, [
        Header("⚾ GAME OVER! ⚾", style_color="#b3262d", style_font_size="36px"),
        "",
        "Final Score:",
        str(state.total_score),
        "",
        "Innings Played:",
        str(state.current_inning),
        "",
        "Total Swings:",
        str(len(state.batting_player)),
        "",
        Button("Play Again", "restart")
    ])


# ROUTE 13: RESTART GAME
@route
def restart(state: State) -> Page:
    """Resets all game information and returns the player to the start page."""

    state.batting_player = []
    state.total_score = 0
    state.batter_eye_focus = 50
    state.bat_strength = 500
    state.bat_type = "wood"
    state.pitcher_strength = 60.0
    state.current_inning = 1
    state.pitch_location = ""
    state.target_row = 0
    state.target_col = 0
    state.misses = 0
    state.batter_name = "Player 1"
    state.outs = 0
    state.inning_scores = [0] * 9
    state.total_runs = 0
    state.inning_runs = [0] * 9

    return index(state)


# ==========================================
# UNIT TESTS
# ==========================================

"""Unit tests for all 12 routes and their main behaviors."""


# TEST 1: index
test_state = State([], 0, 50, 500, "wood", 60.0, 1, "", 0, 0, 0)
test_page = index(test_state)
assert_equal(type(test_page), Page)


# TEST 2: batter_custom
test_state = State([], 0, 50, 500, "wood", 60.0, 1, "", 0, 0, 0)
test_page = batter_custom(test_state)
assert_equal(type(test_page), Page)


# TEST 3: save_batter
test_state = State([], 0, 50, 500, "wood", 60.0, 1, "", 0, 0, 0)
save_batter(test_state, 700, 80)
assert_equal(test_state.bat_strength, 700)
assert_equal(test_state.batter_eye_focus, 80)

# Test batter limits
test_state = State([], 0, 50, 500, "wood", 60.0, 1, "", 0, 0, 0)
save_batter(test_state, 1200, 150)
assert_equal(test_state.bat_strength, 1000)
assert_equal(test_state.batter_eye_focus, 100)

# Test lower batter limits
test_state = State([], 0, 50, 500, "wood", 60.0, 1, "", 0, 0, 0)
save_batter(test_state, 0, 0)
assert_equal(test_state.bat_strength, 1)
assert_equal(test_state.batter_eye_focus, 1)


# TEST 4: bat_custom
test_state = State([], 0, 50, 500, "wood", 60.0, 1, "", 0, 0, 0)
test_page = bat_custom(test_state)
assert_equal(type(test_page), Page)


# TEST 5: save_bat
test_state = State([], 0, 50, 500, "wood", 60.0, 1, "", 0, 0, 0)
save_bat(test_state, "metal")
assert_equal(test_state.bat_type, "metal")


# TEST 6: pitcher_custom
test_state = State([], 0, 50, 500, "wood", 60.0, 1, "", 0, 0, 0)
test_page = pitcher_custom(test_state)
assert_equal(type(test_page), Page)


# TEST 7: save_pitcher
test_state = State([], 0, 50, 500, "wood", 60.0, 1, "", 0, 0, 0)
save_pitcher(test_state, 75.0)
assert_equal(test_state.pitcher_strength, 75.0)

# Test invalid pitcher speed
test_state = State([], 0, 50, 500, "wood", 60.0, 1, "", 0, 0, 0)
test_page = save_pitcher(test_state, 110.0)
assert_equal(test_state.pitcher_strength, 60.0)
assert_equal(type(test_page), Page)

# Test lower invalid pitcher speed
test_state = State([], 0, 50, 500, "wood", 60.0, 1, "", 0, 0, 0)
test_page = save_pitcher(test_state, 0.0)
assert_equal(test_state.pitcher_strength, 60.0)
assert_equal(type(test_page), Page)


# TEST 8: actual_batting
test_state = State([], 0, 50, 500, "wood", 60.0, 1, "", 0, 0, 0)
test_page = actual_batting(test_state)
assert_equal(type(test_page), Page)
assert_equal(test_state.target_row >= 0, True)
assert_equal(test_state.target_row <= 7, True)
assert_equal(test_state.target_col >= 0, True)
assert_equal(test_state.target_col <= 7, True)


# TEST 9: final_score - HIT
original_randint = random.randint
random.randint = lambda minimum, maximum: maximum
test_state = State([], 0, 50, 500, "wood", 60.0, 1, "", 0, 0, 0)
test_state.target_row = 0
test_state.target_col = 0
test_page = final_score(test_state, 1, 1)
assert_equal(len(test_state.batting_player), 1)
assert_equal(test_state.total_runs >= 0, True)
assert_equal(test_state.misses, 0)
assert_equal(test_state.batting_player[0].result != "MISSED BALL!", True)
random.randint = original_randint


# TEST 9: final_score - MISS
test_state = State([], 0, 50, 500, "wood", 60.0, 1, "", 0, 0, 0)
test_state.target_row = 0
test_state.target_col = 0
test_page = final_score(test_state, 9, 9)
assert_equal(len(test_state.batting_player), 1)
assert_equal(test_state.total_runs, 0)
assert_equal(test_state.misses, 1)
assert_equal(test_state.batting_player[0].result, "MISSED BALL!")


# TEST 9B: final_score - TOP OF BALL CREATES A GROUND BALL
original_randint = random.randint
random.randint = lambda minimum, maximum: maximum
test_state = State([], 0, 50, 500, "wood", 60.0, 1, "", 0, 0, 0)
test_state.target_row = 0
test_state.target_col = 0
final_score(test_state, 0, 1)
assert_equal("Ground Ball" in test_state.batting_player[0].result, True)
random.randint = original_randint


# TEST 9C: final_score - BOTTOM OF BALL CREATES A FLY BALL
original_randint = random.randint
random.randint = lambda minimum, maximum: maximum
test_state = State([], 0, 50, 500, "wood", 60.0, 1, "", 0, 0, 0)
test_state.target_row = 0
test_state.target_col = 0
final_score(test_state, 2, 1)
assert_equal("Fly Ball" in test_state.batting_player[0].result, True)
random.randint = original_randint


# TEST 9D: identical contact travels a shorter distance in inning two
original_randint = random.randint
random.randint = lambda minimum, maximum: maximum
early_state = State([], 0, 50, 500, "wood", 60.0, 1, "", 0, 0, 0)
late_state = State([], 0, 50, 500, "wood", 60.0, 2, "", 0, 0, 0)
early_state.target_row = 0
early_state.target_col = 0
late_state.target_row = 0
late_state.target_col = 0
final_score(early_state, 1, 1)
final_score(late_state, 1, 1)
assert_equal(late_state.batting_player[0].distance <
             early_state.batting_player[0].distance, True)
random.randint = original_randint


# TEST 9E: four accumulated runs convert into one point.
original_randint = random.randint
random.randint = lambda minimum, maximum: maximum
run_state = State([], 0, 100, 1000, "metal", 1.0, 1, "", 0, 0, 0)
run_state.target_row = 0
run_state.target_col = 0
final_score(run_state, 1, 1)
assert_equal(run_state.total_runs, 5)
assert_equal(run_state.total_score, 1)
random.randint = original_randint


# TEST 10: one_more_inning
test_state = State([], 0, 50, 500, "wood", 60.0, 1, "", 0, 0, 3)
test_page = one_more_inning(test_state)
assert_equal(test_state.current_inning, 2)
assert_equal(test_state.misses, 0)
assert_equal(type(test_page), Page)




# TEST 10B: change_batter resets misses but keeps score, inning, and history
# (The route returns the user to batter customization.)
test_state = State([], 12, 50, 500, "wood", 60.0, 2, "", 0, 0, 3)
test_state.batting_player.append(
    AtBatters("Random", "1, 1", 60.0, 2, "Ground Ball", 120)
)
test_page = change_batter(test_state)
assert_equal(type(test_page), Page)
assert_equal(test_state.misses, 0)
assert_equal(test_state.total_score, 12)
assert_equal(test_state.current_inning, 2)
assert_equal(len(test_state.batting_player), 1)


# TEST 11: finish_game
test_state = State([], 15, 50, 500, "wood", 60.0, 1, "", 0, 0, 0)
test_page = finish_game(test_state)
assert_equal(type(test_page), Page)
assert_equal(test_state.total_score, 15)


# TEST 12: restart
test_state = State([], 25, 50, 500, "wood", 60.0, 4, "", 0, 0, 2)
test_state.batting_player.append(
    AtBatters("Random", "1, 1", 60.0, 3, "HIT", 100)
)

test_page = restart(test_state)
assert_equal(test_state.total_runs, 0)
assert_equal(test_state.misses, 0)
assert_equal(test_state.current_inning, 1)
assert_equal(len(test_state.batting_player), 0)
assert_equal(test_state.bat_type, "wood")
assert_equal(test_state.bat_strength, 500)
assert_equal(test_state.batter_eye_focus, 50)
assert_equal(type(test_page), Page)


# ==========================================
# START THE WEBSITE
# ==========================================

start_server(State(
    [],
    0,
    50,
    500,
    "wood",
    60.0,
    1,
    "",
    0,
    0,
    0
))
