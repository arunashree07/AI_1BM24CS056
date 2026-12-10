#  (conclusion, [premises])
rules = [
    ("has_fever", ["has_infection"]),
    ("has_flu", ["has_fever", "has_cough"]),
    ("has_cough",["has_sorethroat"])
]
facts = {"has_infection", "has_sorethroat"}


def backward_chain(goal, visited=None):
    if visited is None:
        visited = set()

    if goal in visited:
        return False
    visited.add(goal)

    if goal in facts:
        return True

    for conclusion, premises in rules:
        if conclusion == goal:
            if all(backward_chain(premise, visited.copy()) for premise in premises):
                return True

    return False


print("Can infer 'has_flu'?", backward_chain("has_flu")) 
