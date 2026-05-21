from django import forms

class ContactoForm(forms.Form):
    nombre = forms.CharField(max_length=100, label="Nombre")
    correo = forms.EmailField(label="Correo electrónico")
    mensaje = forms.CharField(widget=forms.Textarea, label="Mensaje")

    def clean_mensaje(self):
        mensaje = self.cleaned_data["mensaje"]
        if len(mensaje) < 10:
            raise forms.ValidationError("El mensaje debe tener al menos 10 caracteres.")
        return mensaje
