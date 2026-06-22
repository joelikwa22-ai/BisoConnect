from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User

from .models import Profile, Notification
from posts.models import Post, Comment
from messaging.models import Message


def home(request):

    if request.method == "POST" and request.user.is_authenticated:

        content = request.POST.get("content")
        image = request.FILES.get("image")

        if content or image:

            Post.objects.create(
                author=request.user,
                content=content,
                image=image
            )

    posts = Post.objects.all().order_by("-created_at")

    unread_messages = 0

    if request.user.is_authenticated:

        unread_messages = Message.objects.filter(
            is_read=False
        ).exclude(
            sender=request.user
        ).filter(
            conversation__participants=request.user
        ).count()

    return render(
        request,
        "home.html",
        {
            "posts": posts,
            "unread_messages": unread_messages,
        }
    )

def register(request):

    if request.method == "POST":

        form = UserCreationForm(request.POST)

        if form.is_valid():

            user = form.save()

            login(request, user)

            return redirect("home")

    else:

        form = UserCreationForm()

    return render(
        request,
        "register.html",
        {
            "form": form
        }
    )


def user_login(request):

    if request.method == "POST":

        form = AuthenticationForm(
            request,
            data=request.POST
        )

        if form.is_valid():

            login(
                request,
                form.get_user()
            )

            return redirect("home")

    else:

        form = AuthenticationForm()

    return render(
        request,
        "login.html",
        {
            "form": form
        }
    )


def user_logout(request):

    logout(request)

    return redirect("home")


def profile(request, username):

    user = get_object_or_404(
        User,
        username=username
    )

    profile = user.profile

    posts = Post.objects.filter(
        author=user
    ).order_by("-created_at")

    return render(
        request,
        "profile.html",
        {
            "profile": profile,
            "posts": posts
        }
    )


@login_required
def edit_profile(request):

    profile = request.user.profile

    if request.method == "POST":

        profile.bio = request.POST.get("bio", "")

        if request.FILES.get("profile_picture"):

            profile.profile_picture = request.FILES.get(
                "profile_picture"
            )

        profile.save()

        return redirect(
            "profile",
            username=request.user.username
        )

    return render(
        request,
        "edit_profile.html",
        {
            "profile": profile
        }
    )


@login_required
def like_post(request, post_id):

    post = get_object_or_404(
        Post,
        id=post_id
    )

    if request.user in post.likes.all():

        post.likes.remove(request.user)

    else:

        post.likes.add(request.user)

        if post.author != request.user:

            Notification.objects.create(
                recipient=post.author,
                sender=request.user,
                message=f"{request.user.username} a aimé votre publication."
            )

    return redirect("home")


@login_required
def add_comment(request, post_id):

    post = get_object_or_404(
        Post,
        id=post_id
    )

    if request.method == "POST":

        content = request.POST.get("content")

        if content:

            Comment.objects.create(
                post=post,
                author=request.user,
                content=content
            )

            if post.author != request.user:

                Notification.objects.create(
                    recipient=post.author,
                    sender=request.user,
                    message=f"{request.user.username} a commenté votre publication."
                )

    return redirect("home")


@login_required
def delete_post(request, post_id):

    post = get_object_or_404(
        Post,
        id=post_id
    )

    if post.author == request.user:

        post.delete()

    return redirect("home")


@login_required
def edit_post(request, post_id):

    post = get_object_or_404(
        Post,
        id=post_id
    )

    if post.author != request.user:

        return redirect("home")

    if request.method == "POST":

        post.content = request.POST.get(
            "content",
            ""
        )

        if request.FILES.get("image"):

            post.image = request.FILES.get(
                "image"
            )

        post.save()

        return redirect("home")

    return render(
        request,
        "edit_post.html",
        {
            "post": post
        }
    )


@login_required
def search_users(request):

    query = request.GET.get("q", "")

    users = User.objects.filter(
        username__icontains=query
    ) if query else User.objects.none()

    return render(
        request,
        "search.html",
        {
            "query": query,
            "users": users
        }
    )


@login_required
def follow_user(request, username):

    user_to_follow = get_object_or_404(
        User,
        username=username
    )

    if user_to_follow != request.user:

        profile = user_to_follow.profile

        if request.user in profile.followers.all():

            profile.followers.remove(
                request.user
            )

        else:

            profile.followers.add(
                request.user
            )

            Notification.objects.create(
                recipient=user_to_follow,
                sender=request.user,
                message=f"{request.user.username} s'est abonné à vous."
            )

    return redirect(
        "profile",
        username=username
    )


@login_required
def notifications(request):

    notifications = Notification.objects.filter(
        recipient=request.user
    ).order_by("-created_at")

    notifications.update(
        is_read=True
    )

    return render(
        request,
        "notifications.html",
        {
            "notifications": notifications
        }
    )