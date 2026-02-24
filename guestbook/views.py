from django.shortcuts import render, get_object_or_404
from .models import Guestbook

def all_messages(request):
    messages = Guestbook.objects.all()
    return render(request, 'guestbook/all_messages.html', {'messages': messages})

def single_message(request, id):
    message = get_object_or_404(Guestbook, id=id)
    return render(request, 'guestbook/single_message.html', {'message': message})