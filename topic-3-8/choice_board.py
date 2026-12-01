# Basketball points tracker: input new game scores, output season stats
scores = []

games_to_add = int(input("How many games to add? "))

for game in range(games_to_add):
    new_score = int(input("Points in game " + str(len(scores) + 1) + ": "))
    scores.append(new_score)

if len(scores) == 0:
    print("No games recorded yet.")
else:
    total = 0
    best = scores[0]

    for score in scores:
        total = total + score
        if score > best:
            best = score

    average = total / len(scores)

    print("Games played:", len(scores))
    print("Total points:", total)
    print("Best game:", best)
    print("Average:", round(average, 1))