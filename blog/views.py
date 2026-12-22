from django.shortcuts import render
from .models import Post
from django.http import HttpResponse


def hello(request):
    return HttpResponse('Hello World!')


def portfolio(request):
    return render(request, 'blog/index.html', {
        'posts': Post.objects.filter(published=True)
    })
