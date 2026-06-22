from django.urls import path
from . import views

urlpatterns = [

    path(
        "",
        views.inbox,
        name="inbox"
    ),

    path(
        "start/<str:username>/",
        views.start_conversation,
        name="start_conversation"
    ),

    path(
        "conversation/<int:conversation_id>/",
        views.conversation_detail,
        name="conversation_detail"
    ),

]