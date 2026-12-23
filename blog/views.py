from django.shortcuts import get_object_or_404, render
from .models import Post
from django.http import HttpResponse


def hello(request):
    return HttpResponse('Hello World!')


def portfolio(request):
    return render(request, 'blog/index.html', {
        'posts': Post.objects.filter(published=True)
    })


def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk, published=True)
    return render(request, 'blog/post_detail.html', {'post': post})
