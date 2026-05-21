# Actividad M6-L4: Formularios en Django

## Objetivos
- Implementar formularios usando clases `Form`.
- Conectar formularios con vistas y plantillas.
- Procesar datos y mostrar errores de validación.
- Reutilizar plantillas con `{% extends %}`.

---

## Estructura del proyecto

```
django_practico4/
├── actividad_m6_l4/
├── config/
│   ├── settings.py
│   └── urls.py
├── core/
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   └── templates/
│       ├── base.html
│       └── contacto.html
└── manage.py
```

---

## Paso 1: Crear el proyecto y la app

```bash
django-admin startproject config .
python manage.py startapp core
```

Agregar `"core"` a `INSTALLED_APPS` en `config/settings.py`:

```python
INSTALLED_APPS = [
    ...
    "django.contrib.staticfiles",
    "core",
]
```

---

## Paso 2: Crear el formulario (`core/forms.py`)

```python
from django import forms

class ContactoForm(forms.Form):
    nombre = forms.CharField(max_length=100, label="Nombre")
    correo = forms.EmailField(label="Correo electrónico")
    mensaje = forms.CharField(widget=forms.Textarea, label="Mensaje")

    def clean_mensaje(self):
        mensaje = self.cleaned_data["mensaje"]
        if len(mensaje) < 10:
            raise forms.ValidationError(
                "El mensaje debe tener al menos 10 caracteres."
            )
        return mensaje
```

- `clean_mensaje` es el método de validación personalizado.
- Se ejecuta automáticamente al llamar `is_valid()`.

---

## Paso 3: Crear la vista (`core/views.py`)

```python
from django.shortcuts import render
from .forms import ContactoForm

def contacto(request):
    if request.method == "POST":
        form = ContactoForm(request.POST)
        if form.is_valid():
            return render(request, "contacto.html",
                          {"form": form, "exito": True})
    else:
        form = ContactoForm()
    return render(request, "contacto.html", {"form": form})
```

- `GET` → formulario vacío.
- `POST` → procesa datos; si válido, muestra éxito; si inválido, muestra errores.

---

## Paso 4: Crear plantillas

### `core/templates/base.html`

```html
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>{% block title %}Mi Sitio{% endblock %}</title>
</head>
<body>
    {% block content %}{% endblock %}
</body>
</html>
```

### `core/templates/contacto.html`

```django
{% extends "base.html" %}

{% block content %}
    <h1>Contacto</h1>
    <form method="POST">
        {% csrf_token %}
        {{ form.as_p }}
        <button type="submit">Enviar</button>
    </form>
    {% if exito %}
        <p>¡Mensaje enviado correctamente!</p>
    {% endif %}
{% endblock %}
```

---

## Paso 5: Configurar URLs

### `core/urls.py`

```python
from django.urls import path
from .views import contacto

urlpatterns = [
    path("contacto/", contacto, name="contacto"),
]
```

### `config/urls.py`

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("core.urls")),
]
```

---

## Paso 6: Migrar y probar

```bash
python manage.py migrate
python manage.py runserver
```

Abrir `http://127.0.0.1:8000/contacto/`.

### Pruebas
1. **Campos vacíos** → errores de campo requerido.
2. **Mensaje corto (< 10 caracteres)** → "El mensaje debe tener al menos 10 caracteres."
3. **Datos válidos** → mensaje "¡Mensaje enviado correctamente!"
