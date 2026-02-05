from django import forms
from .models import IssueRecord

class IssueForm(forms.ModelForm):
    class Meta:
        model = IssueRecord
        fields = ['book']

        