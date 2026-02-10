from django.shortcuts import render
from django.views.generic import ListView, DetailView
from .models import Post 

def index(request):
    return render(request, 'blog/index.html')

def about(request):
    return render(request, 'blog/about_me.html')

class PostList(ListView):
    model = Post
    template_name = 'blog/lista_de_publicaciones.html'
    context_object_name = 'posts'