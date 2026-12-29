from django.shortcuts import render , redirect
from django.contrib import messages
from .forms import ContactForm
from .forms import ContactMessage
# Create your views here.

def contact_view(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request , 'your sms has send successfully')
            return redirect('contact')
    else:
        #GET request par khali from dikhao
        form = ContactForm()
    
    return render(request , 'contact/contact.html' , {'form':form})


def message_list_view(request):
    items = ContactMessage.objects.order_by('-created_at')
    return render(request , 'contact/messages_list.html' , {'items':items})