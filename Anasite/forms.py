from django import forms
from Anasite.models import Contact,newsletter
class NameForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField()
    subject = forms.CharField(max_length=100)
    message = forms.CharField(widget=forms.Textarea)

class ContactForm(forms.ModelForm):
    last_name =forms.CharField(max_length=255)

    class Meta :
         model = Contact
         exclude = ['last_name']

class newsletterForm(forms.ModelForm):

    class Meta:
        model= newsletter
        fields = '__all__'