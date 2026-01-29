from django.shortcuts import render

def students_view(request):
    students = [
        {"name": "Alice", "grade": 85, "passed": True},
        {"name": "Bob", "grade": 45, "passed": False},
        {"name": "Charlie", "grade": 72, "passed": True},
    ]

    return render(request, "students.html", {"students": students})
