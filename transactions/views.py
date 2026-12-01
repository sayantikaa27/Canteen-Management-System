from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Sum

from .models import Transaction
from .forms import TransactionForm


# Dashboard
def dashboard(request):

    total_income = Transaction.objects.filter(
        transaction_type='Income'
    ).aggregate(Sum('amount'))['amount__sum'] or 0

    total_expense = Transaction.objects.filter(
        transaction_type='Expense'
    ).aggregate(Sum('amount'))['amount__sum'] or 0

    profit = total_income - total_expense

    return render(request, 'transactions/dashboard.html', {
        'total_income': total_income,
        'total_expense': total_expense,
        'profit': profit
    })


# CREATE - Add Transaction
def add_transaction(request):

    if request.method == 'POST':
        form = TransactionForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('transaction_list')

    else:
        form = TransactionForm()

    return render(request, 'transactions/add_transaction.html', {
        'form': form
    })


# READ - View Transactions
def transaction_list(request):

    transactions = Transaction.objects.all().order_by('-date')

    return render(request, 'transactions/transaction_list.html', {
        'transactions': transactions
    })


# UPDATE - Edit Transaction
def edit_transaction(request, id):

    transaction = get_object_or_404(Transaction, id=id)

    if request.method == 'POST':
        form = TransactionForm(
            request.POST,
            instance=transaction
        )

        if form.is_valid():
            form.save()
            return redirect('transaction_list')

    else:
        form = TransactionForm(instance=transaction)

    return render(request, 'transactions/edit_transaction.html', {
        'form': form
    })


# DELETE - Delete Transaction
def delete_transaction(request, id):

    transaction = get_object_or_404(Transaction, id=id)

    if request.method == 'POST':
        transaction.delete()
        return redirect('transaction_list')

    return render(request, 'transactions/delete_transaction.html', {
        'transaction': transaction
    })


     
