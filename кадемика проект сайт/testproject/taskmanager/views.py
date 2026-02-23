from django.shortcuts import render
from django.http import HttpResponse, HttpResponseRedirect, HttpResponseNotFound
from .models import Task
from .forms import TaskForm


def index(request):
    tasks = Task.objects.all()
    return render(request, 'taskmanager/index.html', {
        "title": "Список задач",
        "tasks": tasks
    })


def task(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect("/")

    form = TaskForm()
    return render(request, 'taskmanager/task.html', {
        'title': 'Создание задачи',
        'form': form
    })


def contacts(request):
    return render(request, 'taskmanager/index.html', {
        "title": "Контакты"
    })


def delete(request, id):
    try:
        Task.objects.get(id=id).delete()
        return HttpResponseRedirect("/")
    except Task.DoesNotExist:
        return HttpResponseNotFound("<h2>Невозможно удалить задачу - она не найдена</h2>")