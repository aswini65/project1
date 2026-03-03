from django import forms
from .models import Task

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['task_description', 'status']
        widgets = {
            'task_description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter task description'
            }),
            'status': forms.Select(attrs={
                'class': 'form-control'
            })
        }