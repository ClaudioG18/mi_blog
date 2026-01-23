from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Post

class PostList(ListView):
    model = Post
    template_name = 'blog/lista_de_publicaciones.html'

class PostDetail(DetailView):
    model = Post
    template_name = 'blog/detalle_de_publicacion.html'

class PostCreate(CreateView):
    model = Post
    
    fields = ['titulo', 'subtitulo', 'cuerpo', 'autor', 'imagen', 'categoria']
    template_name = 'blog/formulario_publicacion.html'
    success_url = reverse_lazy('post_list')

class PostUpdate(UpdateView):
    model = Post
    
    fields = ['titulo', 'subtitulo', 'cuerpo', 'autor', 'imagen', 'categoria']
    template_name = 'blog/formulario_publicacion.html'
    success_url = reverse_lazy('post_list')

class PostDelete(DeleteView):
    model = Post
    template_name = 'blog/confirmar_eliminacion.html'
    success_url = reverse_lazy('post_list')