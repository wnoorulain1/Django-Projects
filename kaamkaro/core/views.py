from django.shortcuts import render, redirect, get_object_or_404
from .models import Task

def home(request):
    if request.method == "POST":
        title = request.POST["title"]
        if title.strip():
            Task.objects.create(title=title)
        return redirect("home")

    tasks = Task.objects.all()
    return render(request, "home.html", {"tasks": tasks})

def toggle_done(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.done = not task.done
    task.save()
    return redirect("home")

def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    return redirect("home")

