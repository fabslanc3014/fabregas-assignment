# homepage/views.py
from django.http import JsonResponse # type: ignore

# Mock database
students_data = [
    {"id": 1, "name": "Clarence", "course": "BSIT"},
    {"id": 2, "name": "Christine", "course": "BSCPE"},
    {"id": 3, "name": "Kate", "course": "BSCS"},
    {"id": 4, "name": "Lance", "course": "BSIT"},
    {"id": 5, "name": "Nicole", "course": "BSHRM"},
    {"id": 6, "name": "Eunice", "course": "BSOA"},
    {"id": 7, "name": "Collin", "course": "BSA"},
    {"id": 8, "name": "Azineth", "course": "BSIS"}
]

# GET all students
def students(request):
    return JsonResponse(students_data, safe=False)

# GET student by ID (parameter)
def student_detail(request, student_id):
    student = next((s for s in students_data if s["id"] == student_id), None)
    if student:
        return JsonResponse(student, safe=False)
    else:
        return JsonResponse({"error": "Student not found"}, status=404)

# GET by query parameter (e.g. ?course=BSIT)
def students_by_course(request):
    course = request.GET.get("course", None)
    if course:
        filtered = [s for s in students_data if s["course"] == course]
        return JsonResponse(filtered, safe=False)
    return JsonResponse(students_data, safe=False)
