from django.shortcuts import render, get_object_or_404, redirect
from .models import Director
from .forms import DirectorForm


# List all directors
def director_list(request):
    directors = Director.objects.all()
    return render(request, 'director/director_list.html', {
        'directors': directors
    })


# Director detail + show their movies
def director_detail(request, pk):
    director = get_object_or_404(Director, pk=pk)
    movies = director.movies.all()   # related_name='movies'

    return render(request, 'director/director_detail.html', {
        'director': director,
        'movies': movies
    })


# Create director
def director_create(request):
    if request.method == 'POST':
        form = DirectorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('director_list')
    else:
        form = DirectorForm()

    return render(request, 'director/director_form.html', {
        'form': form
    })
