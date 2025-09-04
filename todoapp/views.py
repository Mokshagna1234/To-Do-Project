from django.shortcuts import render,HttpResponse
from .models import Task
from .forms import TaskForm
# Create your views here.

def task_create(request):
    form=TaskForm()
    if request.method=='POST':
        form=TaskForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return HttpResponse('<h1>Task Created Successfully!...')
    return render(request,'task_form.html',{'form': form})

def task_list(request):
    tasks=Task.objects.all()
    return render(request,'task_list.html',{'tasks':tasks})

def task_update(request,pk):
    try:
        task=Task.objects.get(id=pk)
    except Task.DoesNotExist:
        return HttpResponse('<h1>Task Not Found!....')
    form=TaskForm(instance=task)
    if request.method=='POST':
        form=TaskForm(request.POST,request.FILES,instance=task)
        if form.is_valid():
            form.save()
            return HttpResponse('<h1>Task Updated Successfully!...')
    return render(request,'task_form.html',{'form':form})

def task_delete(request,pk):
    try:
        task=Task.objects.get(id=pk)
    except Task.DoesNotExist:
        return HttpResponse('<h1>Task Not Found!....')
    if request.method=='POST':
        task.delete()
        return HttpResponse('<h1>Task Deleted Successfully!...')
    return render(request,'task_delete.html',{'task':task})

def task_detail(request, pk):
    try:
        task = Task.objects.get(id=pk)
    except Task.DoesNotExist:
        return HttpResponse('<h1>Task Not Found</h1>')
    return render(request, 'task_detail.html', {'task': task})