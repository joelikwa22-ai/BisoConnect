from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User

from .models import Conversation, Message


@login_required
def inbox(request):

    conversations = Conversation.objects.filter(
        participants=request.user
    ).order_by("-created_at")

    unread_messages = Message.objects.filter(
        is_read=False
    ).exclude(
        sender=request.user
    ).filter(
        conversation__participants=request.user
    ).count()

    return render(
        request,
        "inbox.html",
        {
            "conversations": conversations,
            "unread_messages": unread_messages,
        }
    )


@login_required
def start_conversation(request, username):

    other_user = get_object_or_404(
        User,
        username=username
    )

    conversation = Conversation.objects.filter(
        participants=request.user
    ).filter(
        participants=other_user
    ).first()

    if not conversation:

        conversation = Conversation.objects.create()

        conversation.participants.add(
            request.user,
            other_user
        )

    return redirect(
        "conversation_detail",
        conversation_id=conversation.id
    )


@login_required
def conversation_detail(request, conversation_id):

    conversation = get_object_or_404(
        Conversation,
        id=conversation_id
    )

    if request.user not in conversation.participants.all():

        return redirect("inbox")

    conversation.messages.exclude(
        sender=request.user
    ).update(
        is_read=True
    )

    if request.method == "POST":

        content = request.POST.get("content")

        if content:

            Message.objects.create(
                conversation=conversation,
                sender=request.user,
                content=content
            )

            return redirect(
                "conversation_detail",
                conversation_id=conversation.id
            )

    messages = conversation.messages.all().order_by(
        "created_at"
    )

    return render(
        request,
        "conversation_detail.html",
        {
            "conversation": conversation,
            "messages": messages
        }
    )