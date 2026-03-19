from django import forms
from .models import Account

class TransactionForm(forms.Form):
    receiver = forms.ModelChoiceField(queryset=Account.objects.none())
    amount = forms.DecimalField(max_digits=12, decimal_places=2, min_value=0.01)

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user')
        super().__init__(*args, **kwargs)
        self.fields['receiver'].queryset = Account.objects.exclude(user=user)