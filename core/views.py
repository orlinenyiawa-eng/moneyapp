from django.shortcuts import render
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Account, Transaction
from .forms import TransactionForm

# Page pour voir le solde
@login_required
def account_detail(request):
    account = Account.objects.get(user=request.user)
    return render(request, 'moneyapp/account_detail.html', {'account': account})

# Page pour effectuer une transaction
@login_required
def send_money(request):
    if request.method == 'POST':
        form = TransactionForm(request.POST, user=request.user)
        if form.is_valid():
            sender_account = Account.objects.get(user=request.user)
            receiver_account = form.cleaned_data['receiver']
            amount = form.cleaned_data['amount']

            # Vérification du solde
            if sender_account.balance >= amount:
                sender_account.balance -= amount
                receiver_account.balance += amount
                sender_account.save()
                receiver_account.save()
                
                # Enregistrer la transaction
                Transaction.objects.create(sender=sender_account, receiver=receiver_account, amount=amount)
                return redirect('account_detail')
            else:
                form.add_error('amount', 'Solde insuffisant')
    else:
        form = TransactionForm(user=request.user)
    return render(request, 'moneyapp/send_money.html', {'form': form})

# Create your views here.
