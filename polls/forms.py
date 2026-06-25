from django import forms

from polls.models import Book

##Example of simple form:
class NameForm(forms.Form):
    your_name=forms.CharField(label="Your Name",max_length=100)

class ContactForm(forms.Form):
    your_name = forms.CharField(label="Your Name", max_length=100)
    subject=forms.CharField(label="Subject",max_length=100)
    message=forms.CharField(label="Message",max_length=100)
    sender=forms.EmailField()

#Actual Author & their publications create form...
class AuthorForm(forms.Form):
    your_name = forms.CharField(label="Your Name", max_length=100)
    sender=forms.EmailField()
    books=forms.CharField(label="Books",max_length=50)

