from django import forms

from qrmomentra_events.models import Events

class CreateEventForm(forms.ModelForm):
    class Meta:
        model = Events
        fields = ['name', 'description']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Your Event Name',
                'required': True,
                'class': 'h1 mb-3',
                'style': 'background-color: transparent; border: none; border-bottom: 2px solid #adb5bd; width: 100%;',
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control bg-secondary text-light',
                'placeholder': 'Event Description (Optional)',
                'style': 'width: 100%;',
                'rows': 4,
                'required': False,
            }),
        }