from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404, redirect, render

from .forms import PostForm, ProfileForm, TagForm
from .models import Post, Profile, Tag

def home(request):
    return render(request, "myapp/home.html")

def user_list(request):
    users = User.objects.all().order_by("username")
    return render(request, "myapp/user_list.html", {"users": users})

def profile_create (request, user_id):
    user = get_object_or_404(User, pk=user_id)
    if hasattr(user,"profile"): #one user, one profile
        return redirect("profile_detail", pk=user.profile.pk)
    
    if request.method == "POST":
        form = ProfileForm(request.POST)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = user
            profile.save()
            return redirect("profile_detail", pk=profile.pk)
    else:
            form = ProfileForm()
            
    context = {"form": form, "action": "create", "owner": user}
    return render(request, "myapp/profile_form.html", context)    
    
def profile_detail(request, pk):
        profile = get_object_or_404(Profile, pk=pk)
        context = {"profile": profile}
        return render(request, "myapp/profile_detail.html", context)
    
def profile_update(request, pk):
        profile = get_object_or_404(Profile, pk=pk)
        if request.method == "POST":
            form = ProfileForm(request.POST, instance=profile)
            if form.is_valid():
                form.save()
                return redirect("profile_detail", pk=profile.pk)
        else:
                form = ProfileForm(instance=profile)
                
        context = {"form": form, "action": "Update", "owner": profile.user}
        return render(request, "myapp/profile_form.html", context) 
        
def profile_delete(request, pk):
        profile = get_object_or_404(Profile, pk=pk)
        if request.method == "POST":
            profile.delete()
            return redirect("user_list")
        context = {"profile": profile}
        return render(request, "myapp/profile_delete.html", context)
    
def post_list(request):
    posts = Post.objects.select_related("author")
    context = {"posts": posts}
    return render(request, "myapp/post_list.html", context)

def user_posts(request, user_id):
    author = get_object_or_404(User, pk=user_id)
    posts = author.posts.all()
    context = {"author": author, "posts": posts}
    return render(request, "myapp/user_posts.html", context)

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    context = {"post": post}
    return render(request, "myapp/post_detail.html", context)

def post_create(request, user_id):
    author = get_object_or_404(User, pk=user_id)
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = author
            post.save()
            return redirect("post_detail", pk=post.pk)
        else:
            form = PostForm()
        context = {"form": form, "action": "Write", "author": author}
        return render(request, "myapp/post_form.html", context)
    
def post_update(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == "POST":
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            form.save()
            return redirect("post_detail", pk=post.pk)
        else:
            form = PostForm(instance=post)
        context = {"form": form, "action": "Update", "author": post.author}
        return render(request, "myapp/post_form.html", context)
    
def post_delete(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == "POST":
        author_id = post.author.pk
        post.delete()
        return redirect("user_posts", user_id=author_id)
    context = {"post": post}
    return render(request, "myapp/post_delete.html", context)    
         
def post_create(request, user_id):
    author = get_object_or_404(User, pk=user_id)
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = author
            post.save()
            form.save_m2m()
            return redirect("post_detail", pk=post.pk)
    else:
        form = PostForm()
        
    context = {"form": form, "action": "Write", "author": author}
    return render(request, "myapp/post_form.html", context)

def tag_list(request):
    tags = Tag.objects.all()
    return render(request, "myapp/tag_list.html", {"tags": tags})

def tag_create(request):
    if request.method == "POST":
        form = TagForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("tag_list")
    else:
            form = TagForm() 
            
    return render(request, "myapp/tag_form.html", {"form": form}) 
    
def tag_detail(request, pk):
    tag = get_object_or_404(Tag, pk=pk)
    posts = tag.posts.select_related("author")
    context = {"tag": tag, "posts": posts}
    return render(request, "myapp/tag_detail.html", context)                        
        