from django import forms

from products.models import Accident

class AccidentForm(forms.ModelForm):
    class Meta:
        model = Accident
        fields = '__all__'