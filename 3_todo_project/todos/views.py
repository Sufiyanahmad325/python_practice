from django.shortcuts import render ,redirect, get_object_or_404
from .models import Todo
from .forms import TodoForm
from django.views.decorators.http import require_POST

# Create your views here.

def todo_list_create_view(request):
    if request.method == "POST":
        form = TodoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('todo_list')
    else:
        form = TodoForm()

    todos = Todo.objects.all()
    pending_count = Todo.objects.filter(isCompleted=False).count()


    context = {
        'form': form,
        'todos': todos,
        'pending_count': pending_count,
    }

    return render(request , 'todo/todo_list.html' , context)


@require_POST
def todo_toggle(request,pk):
    todo = get_object_or_404(Todo , pk=pk)
    todo.isCompleted = not todo.isCompleted
    todo.save()
    return redirect('todo_list')


def todo_edit(request,pk):
    todo = get_object_or_404(Todo, pk=pk)
    if request.method == 'POST':
        form = TodoForm(require_POST , instance=todo)
        if form.is_valid():
            form.save()
            return redirect('todo_list')
    else:
        form = TodoForm(instance=todo)
    
    return render(request , 'todos.todo_edit.html',{
        'form':form,
        'todo':todo,
    })

@require_POST
def todo_delete(request,pk):
    todo = get_object_or_404(Todo,pk=pk)
    todo.delete()
    return redirect("todo_list")