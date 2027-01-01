from django.db import models

# Create your models here.
from django.db import models

# Create your models here.

class Todo(models.Model):
    title=models.CharField(max_length=200)
    isCompleted= models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    #when programmer use Todo.objects.all() then it will give result in descending order 
    class Meta:
        ordering=['-created_at']
    
    def __str__(self):
        return self.title