from django import forms

from app1.models import emp

class emp_form(forms.ModelForm):
    class Meta:
        model = emp
        fields = '__all__'

