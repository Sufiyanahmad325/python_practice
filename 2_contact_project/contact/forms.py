from django import forms
from .models import ContactMessage


class contactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name':forms.TextInput(attrs={'placeholder':'Enter your Name', 'class':'form-input'}),
            'email':forms.EmailInput(attrs={'placeholder':'Enter your Email id' , 'class':'from-input'}),
            'subject': forms.TextInput(attrs={'placeholder': 'Subject', 'class': 'form-input'}),
            'message': forms.Textarea(attrs={'placeholder': 'Apna message yahan likhein...', 'rows': 4, 'class': 'form-input'}),
        }