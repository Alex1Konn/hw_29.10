from django.shortcuts import render
from .forms import ContactForm


def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():

            return render(request, 'hw/success.html')
    else:
        form = ContactForm()

    return render(request, 'hw/contact.html', {'form': form})