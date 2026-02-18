from django.shortcuts import render, get_object_or_404, redirect
from .models import Movie
from .forms import MovieForm


# List all movies
def movie_list(request):
    movies = Movie.objects.select_related('director').all()
    return render(request, 'movie/movie_list.html', {
        'movies': movies
    })


# Movie detail
def movie_detail(request, pk):
    movie = get_object_or_404(Movie, pk=pk)
    return render(request, 'movie/movie_detail.html', {
        'movie': movie
    })


# Create movie
def movie_create(request):
    if request.method == 'POST':
        form = MovieForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('movie_list')
    else:
        form = MovieForm()

    return render(request, 'movie/movie_form.html', {
        'form': form
    })
