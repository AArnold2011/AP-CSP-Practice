"""Game Status: refactor render_status without changing its behavior."""

# Keep a value between minimum and maximum.
def clamp(value, minimum, maximum):
    bounded = value
    if bounded < minimum:
        bounded = minimum
    elif bounded > maximum:
        bounded = maximum
    return bounded


# current should already be bounded; // keeps the whole-number part.
def make_bar(current, maximum, width):
    filled = current * width // maximum
    bar = "["
    for position in range(width):
        if position < filled:
            bar = bar + "#"
        else:
            bar = bar + "-"
    bar = bar + "]"
    return bar


# One meter line for any resource: bound it, build its bar, label it.
def meter_line(label, value, maximum):
    shown = clamp(value, 0, maximum)
    bar = make_bar(shown, maximum, 10)
    return label + "  " + bar + " " + str(shown) + "/" + str(maximum)


def format_time(seconds):
    minutes = seconds // 60
    remainder = seconds % 60
    text = str(minutes) + ":"
    if remainder < 10:
        text = text + "0"
    text = text + str(remainder)
    return text


def total_score(scores):
    total = 0
    for score in scores:
        total = total + score
    return total


def highest_score(scores):
    highest = scores[0]
    for score in scores:
        if score > highest:
            highest = score
    return highest


def count_at_least(scores, minimum):
    count = 0
    for score in scores:
        if score >= minimum:
            count = count + 1
    return count


def choose_level(total):
    if total < 100:
        level = "Rookie"
    elif total < 250:
        level = "Skilled"
    else:
        level = "Expert"
    return level


def render_status(name, health, energy, elapsed_seconds, best_seconds, scores):
    total = total_score(scores)
    highest = highest_score(scores)
    strong_count = count_at_least(scores, 80)

    # \n separates the lines; there is no final \n.
    report = "PLAYER: " + name
    report = report + "\n" + meter_line("Health", health, 100)
    report = report + "\n" + meter_line("Energy", energy, 60)
    report = report + "\nLevel:  " + choose_level(total)
    report = report + "\nTime:   " + format_time(elapsed_seconds)
    report = report + "\nBest:   " + format_time(best_seconds)
    report = report + "\nRecent: total=" + str(total)
    report = report + ", best=" + str(highest) + ", 80+=" + str(strong_count)
    return report


# Supplied demo. This guard keeps the demo from running when tests import the file.
if __name__ == "__main__":
    print(render_status("Nova", 75, 18, 125, 119, [40, 50, 90]))
    print()
    print(render_status("Orion", 110, -4, 61, 60, [80, 80, 90]))
