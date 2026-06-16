with open("Hi-score.txt") as f:
    highscore = f.read()
    highscore = int(highscore) if highscore else 0 

for score in range(1,62):
    print(score)

if(score>=highscore):
    with open("Hi-score.txt", "w") as f:
        f.write(str(score))

else:
    print("You havn't  cross highscore")

