from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.urls import reverse
from .models import Classe, Etudiant, Inscription
from .forms import ClasseForm, EtudiantForm, InscriptionForm

def dashboard(request):
    total_etudiants = Etudiant.objects.count()
    total_classes = Classe.objects.count()
    total_inscriptions = Inscription.objects.count()

    # compute inscriptions per class for chart
    data = []
    labels = []
    for c in Classe.objects.all().order_by('nom'):
        labels.append(c.nom)
        data.append(Inscription.objects.filter(classe=c).count())

    recent_etudiants = Etudiant.objects.order_by('-id')[:5]
    recent_inscriptions = Inscription.objects.select_related('etudiant','classe').order_by('-id')[:5]

    context = {
        'total_etudiants': total_etudiants,
        'total_classes': total_classes,
        'total_inscriptions': total_inscriptions,
        'chart_labels': labels,
        'chart_data': data,
        'recent_etudiants': recent_etudiants,
        'recent_inscriptions': recent_inscriptions,
    }
    return render(request, 'dashboard.html', context)

def index(request):
    return render(request, 'index.html')

def list_with_crud(request, model, form_class, template_folder, search_fields):
    # Generic list handler
    qs = model.objects.all().order_by('id')
    q = request.GET.get('q', '').strip()
    if q:
        # simple OR search across fields
        from django.db.models import Q
        query = Q()
        for f in search_fields:
            query |= Q(**{f + '__icontains': q})
        qs = qs.filter(query)
    if not qs.exists():
        empty = True
    else:
        empty = False

    # pagination
    page = request.GET.get('page', 1)
    paginator = Paginator(qs, 5)  # 5 per page
    page_obj = paginator.get_page(page)

    context = {
        'object_list': page_obj.object_list,
        'page_obj': page_obj,
        'paginator': paginator,
        'q': q,
        'empty': empty,
        'template_folder': template_folder,
    }
    return context

# Classe views
def classes_list(request):
    context = list_with_crud(request, Classe, ClasseForm, 'classes', ['nom', 'niveau'])
    return render(request, 'classes/liste.html', context)

def classe_create(request):
    if request.method == 'POST':
        form = ClasseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('classes_list')
    else:
        form = ClasseForm()
    return render(request, 'classes/formulaire.html', {'form': form})

def classe_update(request, pk):
    obj = get_object_or_404(Classe, pk=pk)
    if request.method == 'POST':
        form = ClasseForm(request.POST, instance=obj)
        if form.is_valid():
            form.save()
            return redirect('classes_list')
    else:
        form = ClasseForm(instance=obj)
    return render(request, 'classes/formulaire.html', {'form': form, 'obj': obj})

def classe_delete(request, pk):
    obj = get_object_or_404(Classe, pk=pk)
    if request.method == 'POST':
        obj.delete()
        return redirect('classes_list')
    return render(request, 'classes/confirm_delete.html', {'obj': obj})

# Etudiant views
def etudiants_list(request):
    context = list_with_crud(request, Etudiant, EtudiantForm, 'etudiants',
                            ['nom', 'prenom', 'email', 'telephone'])
    return render(request, 'etudiants/liste.html', context)

def etudiant_create(request):
    if request.method == 'POST':
        form = EtudiantForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('etudiants_list')
    else:
        form = EtudiantForm()
    return render(request, 'etudiants/formulaire.html', {'form': form})

def etudiant_update(request, pk):
    obj = get_object_or_404(Etudiant, pk=pk)
    if request.method == 'POST':
        form = EtudiantForm(request.POST, instance=obj)
        if form.is_valid():
            form.save()
            return redirect('etudiants_list')
    else:
        form = EtudiantForm(instance=obj)
    return render(request, 'etudiants/formulaire.html', {'form': form, 'obj': obj})

def etudiant_delete(request, pk):
    obj = get_object_or_404(Etudiant, pk=pk)
    if request.method == 'POST':
        obj.delete()
        return redirect('etudiants_list')
    return render(request, 'etudiants/confirm_delete.html', {'obj': obj})

# Inscription views
def inscriptions_list(request):
    context = list_with_crud(request, Inscription, InscriptionForm, 'inscriptions',
                            ['etudiant__nom', 'etudiant__prenom', 'classe__nom'])
    return render(request, 'inscriptions/liste.html', context)

def inscription_create(request):
    if request.method == 'POST':
        form = InscriptionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('inscriptions_list')
    else:
        form = InscriptionForm()
    return render(request, 'inscriptions/formulaire.html', {'form': form})

def inscription_update(request, pk):
    obj = get_object_or_404(Inscription, pk=pk)
    if request.method == 'POST':
        form = InscriptionForm(request.POST, instance=obj)
        if form.is_valid():
            form.save()
            return redirect('inscriptions_list')
    else:
        form = InscriptionForm(instance=obj)
    return render(request, 'inscriptions/formulaire.html', {'form': form, 'obj': obj})

def inscription_delete(request, pk):
    obj = get_object_or_404(Inscription, pk=pk)
    if request.method == 'POST':
        obj.delete()
        return redirect('inscriptions_list')
    return render(request, 'inscriptions/confirm_delete.html', {'obj': obj})
