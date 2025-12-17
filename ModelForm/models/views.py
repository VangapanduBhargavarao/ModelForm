from django.shortcuts import render,redirect
from .forms import Contact_form
from .models import Contact

# Create your views here.
def create_view(request,):
    if request.method=='POST':
        form=Contact_form(request.POST)
        if form.is_valid():
            form.save()
            return redirect('show_list')
    else:
        form=Contact_form()
    return render(request,'contact_form.html',{'form':form})

def show(request):
    data=Contact.objects.all()
    return render(request,'show.html',{'result':data})