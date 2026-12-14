from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from .models import Category, Post


def published_posts():
    return (
        Post.objects.filter(
            is_published=True,
            category__is_published=True,
            pub_date__lte=timezone.now(),
        )
        .select_related('author', 'category', 'location')
        .order_by('-pub_date', '-pk')
    )


def index(request: HttpRequest) -> HttpResponse:
    return render(request, 'blog/index.html', {
        'post_list': published_posts()[:5],
    })


def post_detail(request: HttpRequest, post_id: int) -> HttpResponse:
    post = get_object_or_404(published_posts(), pk=post_id)
    return render(request, 'blog/detail.html', {'post': post})


def category_posts(request: HttpRequest, category_slug: str) -> HttpResponse:
    category = get_object_or_404(
        Category, slug=category_slug, is_published=True,
    )
    return render(request, 'blog/category.html', {
        'category': category,
        'post_list': published_posts().filter(category=category),
    })
