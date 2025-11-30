from datetime import date

def calculate_urgency(due_date):
    today = date.today()
    if not due_date:
        return 0
    days_left = (due_date - today).days
    if days_left < 0:
        return 15
    elif days_left == 0:
        return 12
    elif days_left <= 3:
        return 8
    elif days_left <= 7:
        return 5
    else:
        return 1

def score_task(task, dependency_graph):
    urgency = calculate_urgency(task.get('due_date'))
    effort_score = max(0, 10 - task.get('estimated_hours', 1))
    dep_score = len(task.get('dependencies', [])) * 1.5
    importance = task.get('importance', 5)
    score = (importance * 2) + urgency + effort_score + dep_score
    explanation = f"Urgency={urgency}, Importance={importance}, Effort={effort_score}, Deps={dep_score}"
    return score, explanation

def detect_cycle(graph):
    visited = set()
    stack = set()

    def dfs(node):
        if node in stack:
            return True
        if node in visited:
            return False
        visited.add(node)
        stack.add(node)
        for child in graph.get(node, []):
            if dfs(child):
                return True
        stack.remove(node)
        return False

    for n in graph:
        if dfs(n):
            return True
    return False
