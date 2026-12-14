from django.shortcuts import render 
from Anasite.models import Contact
from Anasite.forms import ContactForm
from django.http import HttpResponse, JsonResponse, HttpResponseRedirect
from django.contrib import messages
from django.shortcuts import render, redirect

def index_view(request):
    return render(request,'Anasite/index.html')
def about_view(request):
    return render(request,'Anasite/about.html')


def test_view(request):
    if request.method == 'POST':
      form = ContactForm(request.POST)
      if form.is_valid():
         form.save()
         return HttpResponse('Form submitted successfully')
      else:
         return HttpResponse('not valid')
         

    form = ContactForm()    
    return render(request,'test.html',{'form':form})

def newsletter_view(request):
    if request.method== 'POST':
        pass  # بعداً تکمیل می‌شود
    return HttpResponseRedirect('/')    
        


def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            contact = form.save(commit=False)
            contact.name = 'ناشناس'
            contact.save()
            messages.success(request, '.پیام شما با موفقیت ثبت شد')
            return redirect('Anasite:contact')
        else:
            messages.error(request, 'پیام ثبت نشد.')
    else:
        form = ContactForm()

    return render(request, 'Anasite/contact.html', {'form': form})