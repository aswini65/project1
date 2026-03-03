from django.shortcuts import render, redirect
from .forms import TaskForm
from .models import Task
from .forms import TaskForm

def task_view(request):

    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('task_page')
    else:
        form = TaskForm()

    tasks = Task.objects.all().order_by('-task_id')

    return render(request, 'task_page.html', {
        'form': form,
        'tasks': tasks
    })