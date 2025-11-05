from django import forms
from .models import IrisData

class IrisForm(forms.ModelForm):
    class Meta:
        model = IrisData
        fields = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width']
        widgets = {
            'sepal_length': forms.NumberInput(attrs={'step': '0.1', 'placeholder': 'Sepal Length (cm)'}),
            'sepal_width': forms.NumberInput(attrs={'step': '0.1', 'placeholder': 'Sepal Width (cm)'}),
            'petal_length': forms.NumberInput(attrs={'step': '0.1', 'placeholder': 'Petal Length (cm)'}),
            'petal_width': forms.NumberInput(attrs={'step': '0.1', 'placeholder': 'Petal Width (cm)'}),
        }
        labels = {
            'sepal_length': 'Sepal Length (cm)',
            'sepal_width': 'Sepal Width (cm)',
            'petal_length': 'Petal Length (cm)',
            'petal_width': 'Petal Width (cm)',
        } 