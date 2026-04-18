from django.shortcuts import render, get_object_or_404
from .models import Historia

def lista_historias(request):
    historias = Historia.objects.all()
    return render(request, 'doctora/lista_historias.html', {'historias': historias})

def detalle_historia(request, historia_id):
    historia = get_object_or_404(Historia, id=historia_id)
    recetas = historia.recetas.all()
    return render(request, 'doctora/detalle_historia.html', {
        'historia': historia,
        'recetas': recetas,
    })