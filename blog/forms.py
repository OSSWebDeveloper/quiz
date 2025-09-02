from django import forms
from .models import Odam

class NameForm(forms.Form):
    username = forms.CharField(label='Ismingizni kiriting', max_length=50)

    def clean_username(self):
        username = self.cleaned_data['username'].strip()
        if not Odam.objects.filter(name__iexact=username).exists():
            raise forms.ValidationError("Bunday ism bazada topilmadi!")
        return username
