from django.urls import path
from . import views

urlpatterns = [

    path(
        "",
        views.home,
        name="home"
    ),

    path(
        "register/",
        views.register,
        name="register"
    ),

    path(
        "login/",
        views.user_login,
        name="login"
    ),

    path(
        "logout/",
        views.user_logout,
        name="logout"
    ),

    path(
        "edit-profile/",
        views.edit_profile,
        name="edit_profile"
    ),

    path(
        "search/",
        views.search_users,
        name="search_users"
    ),

    path(
    "notifications/",
    views.notifications,
    name="notifications"
),

    path(
        "like/<int:post_id>/",
        views.like_post,
        name="like_post"
    ),

    path(
        "comment/<int:post_id>/",
        views.add_comment,
        name="add_comment"
    ),

    path(
        "delete-post/<int:post_id>/",
        views.delete_post,
        name="delete_post"
    ),

    path(
    "edit-post/<int:post_id>/",
    views.edit_post,
    name="edit_post"
),

    path(
        "profile/<str:username>/",
        views.profile,
        name="profile"
    ),

   path(
    "follow/<str:username>/",
    views.follow_user,
    name="follow_user"
),


]