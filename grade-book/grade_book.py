
from pathlib import Path
def grade_for_score(score:int)->str:
    if score>=90:
        grade="A"
    elif score>=80 and score<90:
        grade="B"
    elif score>=70 and score<80:
        grade="C"
    elif score>=60 and score<70:
        grade="D"
    else:
        grade="F"
    return grade
def average_score(scores:dict)->float:
    Sum=0
    if scores!={}:
        for k,v in scores.items():
            Sum+=v
        avg=Sum/(len(scores))
    else:
        avg=0.0
    return avg

def parseline(line: str) -> tuple[str, int]:
    score = line.split(",")

    if len(score) != 2:
        raise ValueError("Invalid line format")

    name = score[0]
    Score = int(score[1])

    return (name, Score)


def load_scores(path: Path) -> dict[str, int]:
    path = Path(path)
    content = path.read_text()
    splitting = content.splitlines()

    scores = {}

    for line_number, line in enumerate(splitting, start=1):
        name, score = parseline(line)
        scores[name] = score

    return scores 
def highest(scores):
    high=max(scores.items(),key=lambda item:item[1])
    return high
def lowest(scores):
    low=min(scores.items(),key=lambda item:item[1])
    return low
