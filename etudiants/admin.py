from django.contrib import admin
from .models import Etudiant

@admin.register(Etudiant)
class EtudiantAdmin(admin.ModelAdmin):
    list_display = ('prenom', 'nom', 'filiere', 'moyenne', 'date')
    search_fields = ('prenom', 'nom', 'filiere')