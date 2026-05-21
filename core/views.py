from django.shortcuts import render
from .forms import ContactoForm

def contacto(request):
    if request.method == "POST":
        form = ContactoForm(request.POST)
        if form.is_valid():
            return render(request, "contacto.html", {"form": form, "exito": True})
    else:
        form = ContactoForm()
    return render(request, "contacto.html", {"form": form})
