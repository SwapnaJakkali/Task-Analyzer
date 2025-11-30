from rest_framework.decorators import api_view
from rest_framework.response import Response
from .scoring import score_task, detect_cycle
from datetime import datetime

@api_view(['POST'])
def analyze_tasks(request):
    tasks = request.data
    if not isinstance(tasks, list):
        return Response({'error': 'Expected a list of tasks'}, status=400)

    dep_graph = {t.get('title'): t.get('dependencies', []) for t in tasks if t.get('title')}
    if detect_cycle(dep_graph):
        return Response({'error': 'Circular dependency detected'}, status=400)

    result = []
    for t in tasks:
        due = t.get('due_date')
        if isinstance(due, str):
            try:
                t['due_date'] = datetime.strptime(due, '%Y-%m-%d').date()
            except Exception:
                return Response({'error': f"Invalid due_date for task {t.get('title')}"}, status=400)
        score, explanation = score_task(t, dep_graph)
        t['score'] = score
        t['explanation'] = explanation
        result.append(t)

    result.sort(key=lambda x: x['score'], reverse=True)
    return Response(result)

@api_view(['GET'])
def suggest_tasks(request):
    return Response({'message': 'POST to /api/tasks/analyze/ with tasks to get suggestions.'})
