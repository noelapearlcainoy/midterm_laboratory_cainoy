from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import TemplateView, ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Post


class HomePageView(TemplateView):
    template_name = 'app/home.html'


class AboutPageView(TemplateView):
    template_name = 'app/about.html'


class BlogListView(ListView):
    model = Post
    context_object_name = 'posts'
    template_name = 'app/blog_list.html'


class BlogDetailView(DetailView):
    model = Post
    context_object_name = 'post'
    template_name = 'app/blog_detail.html'


class BlogCreateView(CreateView):  
    model = Post
    fields = ['title', 'author', 'body'] 
    template_name = 'app/blog_create.html'
    success_url = reverse_lazy('blog')   


    
class BlogUpdateView(UpdateView):
    model = Post
    fields = ['title', 'author', 'body']
    template_name = 'app/blog_update.html'
    success_url = reverse_lazy('blog')
    

class BlogDeleteView(DeleteView):
    model = Post
    template_name = 'app/blog_delete.html'  
    success_url = reverse_lazy('blog')   
