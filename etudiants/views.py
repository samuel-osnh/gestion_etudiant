from django.shortcuts import render, redirect, get_object_or_404
from .models import Etudiant
from django.db.models import Q


# Create your views here.
def liste_etudiants(request):
    query = request.GET.get('q', '')
    if query:
        etudiants = Etudiant.objects.filter(
            Q(nom__icontains=query) |
            Q(prenom__icontains=query) |
            Q(filiere__icontains=query)
        )
    
    else:
        etudiants = Etudiant.objects.all()
        
    moyenne_generale = 0
    if etudiants.exists():
        moyenne_generale = sum(e.moyenne for e in etudiants)/len(etudiants)
        
    return render(request, 'liste.html', {
        'etudiants': etudiants,
        'moyenne_generale': moyenne_generale,
        'query': query
    })
    
def ajouter_etudiant(request):
    if request.method == 'POST':
        Etudiant.objects.create(
            nom=request.POST['nom'],
            prenom=request.POST['prenom'],
            filiere=request.POST['filiere'],
            moyenne=float(request.POST['moyenne'])
        )
        return redirect('liste_etudiants')
    return render(request, 'ajouter.html')

def modifier_etudiant(request, id):
    etudiant = get_object_or_404(Etudiant, id=id)
    if request.method == 'POST':
        etudiant.nom = request.POST['nom']
        etudiant.prenom = request.POST['prenom']
        etudiant.filiere = request.POST['filiere']
        etudiant.moyenne = float(request.POST['moyenne'])
        etudiant.save()
        return redirect('liste_etudiants')
    return render(request, 'modifier.html', {'etudiant': etudiant})

def supprimer_etudiant(request, id):
    etudiant = get_object_or_404(Etudiant, id=id)
    etudiant.delete()
    return redirect('liste_etudiants')