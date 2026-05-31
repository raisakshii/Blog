from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.contrib import messages
from .models import Blog, Category
from .forms import BlogForm


# Create your views here.


def index(request):
    all_posts = Blog.objects.order_by('-id')
    # Build a list with only one post per category (keep the newest per category)
    posts = []
    seen_categories = set()
    for p in all_posts:
        slug = p.category.slug if p.category else None
        if slug and slug not in seen_categories:
            posts.append(p)
            seen_categories.add(slug)
        if len(posts) >= 8:
            break
    main_post = Blog.objects.filter(Main_post=True).order_by('-id')[:1]
    recent = Blog.objects.filter(section='Recent').order_by('-id')[:5]
    cat = Category.objects.all()

    # If the hero/main post is present, remove it from the posts list
    # so the same category/post doesn't appear twice on the homepage.
    if main_post:
        try:
            hero_slug = main_post[0].blog_slug
            posts = [p for p in posts if p.blog_slug != hero_slug]
        except Exception:
            # If something unexpected happens, leave posts unchanged
            pass

    context = {
        'posts': posts,
        'post': posts,
        'main_post': main_post,
        'recent': recent,
        'cat': cat,
    }

    return render(request, 'index.html', context)


def blog_detail(request, slug):
    posts = Blog.objects.order_by('-id')
    category = Category.objects.all()
    post = get_object_or_404(Blog, blog_slug=slug)

    context = {
        'posts': posts,
        'category': category,
        'post': post,
    }

    return render(request, 'blog_detail.html', context)


@login_required
def blog_create(request):
    if request.method == 'POST':
        form = BlogForm(request.POST, request.FILES)
        if form.is_valid():
            blog = form.save(commit=False)
            blog.author = request.user
            blog.author_name = request.user.username
            blog.save()
            messages.success(request, 'Post created successfully.')
            return redirect(blog.get_absolute_url())
    else:
        form = BlogForm()

    return render(request, 'blog_form.html', {'form': form, 'action': 'Create'})


@login_required
def blog_update(request, slug):
    post = get_object_or_404(Blog, blog_slug=slug)
    if post.author != request.user and not request.user.is_staff:
        return HttpResponseForbidden('You are not allowed to edit this post')

    if request.method == 'POST':
        form = BlogForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, 'Post updated successfully.')
            return redirect(post.get_absolute_url())
    else:
        form = BlogForm(instance=post)

    return render(request, 'blog_form.html', {'form': form, 'action': 'Edit'})


@login_required
def blog_delete(request, slug):
    post = get_object_or_404(Blog, blog_slug=slug)
    if post.author != request.user and not request.user.is_staff:
        return HttpResponseForbidden('You are not allowed to delete this post')

    if request.method == 'POST':
        post.delete()
        messages.success(request, 'Post deleted successfully.')
        return redirect('home')

    return render(request, 'blog_confirm_delete.html', {'post': post})


def category(request, slug):

    blog_cat = Blog.objects.filter(category__slug=slug)

    context = {
        'blog_cat': blog_cat,
        'active_category': slug,
    }

    return render(request, 'category.html', context)


def contact(request):
    return render(request, 'contact.html')

def contact(request):

    return render(request, 'contact.html')    