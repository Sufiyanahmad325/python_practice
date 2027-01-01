from django.shortcuts import render ,redirect
from .models import Todo
from .forms import TodoForm

# Create your views here.

def todo_list_create_view(request):
    if request.method == "POST":
        form = TodoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('todo_list')
        else:
            form = TodoForm()

    todos = Todo.object.all()
    pending_count = Todo.objects.filter(is_completed=False).count()


    context = {
        'form': form,
        'todos': todos,
        'pending_count': pending_count,
    }

    return render(request , 'todos/todo_list.html' , context)
