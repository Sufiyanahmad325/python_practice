from django import forms
from .models import ContactMessage


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'subject', 'message']
        widgets = {
            'name':forms.TextInput(attrs={'placeholder':'Enter your Name', 'class':'form-input'}),
            'email':forms.EmailInput(attrs={'placeholder':'Enter your Email id' , 'class':'from-input'}),
            'subject': forms.TextInput(attrs={'placeholder': 'Subject', 'class': 'form-input'}),
            'message': forms.Textarea(attrs={'placeholder': 'Apna message yahan likhein...', 'rows': 4, 'class': 'form-input'}),
        }

    
    # custum validation (min length will 3 latters of name )

    def clean_name(self):
        name = self.cleaned_data.get('name' , '').strip()
        if len(name) < 3:
            raise forms.ValidationError('name most be min 3 charactor')
        return name
    
    # custom validation (Message most be 10 latter)
    def clean_message(self):
        message= self.cleaned_data.get('message' , '').strip()

        if len(message) < 10 :
            raise forms.ValidationError('message most be 10 characters')
        return message