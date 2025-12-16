from django.shortcuts import render, redirect

from app1.models import emp
from app1.forms import emp_form
# Create your views here.
def details(request):
    data = emp.objects.all()
    context = {
        'data' : data
    }

    return render(request, 'home.html', context)


def employee_form(request):
    form = emp_form()
    if request.method == 'POST':
        form = emp_form(request.POST)
        if form.is_valid():
            form.save()
            return redirect('emp_detalis')
    else:
        form = emp_form()
    context = {
        'form' : form
    }
    return render(request, 'empform.html', context)
