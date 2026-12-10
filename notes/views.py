from .forms import NoteForm
from django.shortcuts import render, redirect
from .models import Note
from django.contrib.auth.forms import UserCreationForm


def index(request):
    if request.method == "POST":
        form = NoteForm(request.POST)

        if form.is_valid() and request.user.is_authenticated:

            Note.objects.create(
                title=form.cleaned_data["title"],
                content=form.cleaned_data["content"],
                owner=request.user
            )

            return redirect("/")

    else:
        form = NoteForm()

    note_list = Note.objects.order_by("-created_at")
    context = {"note_list": note_list, "form": form}
    return render(request, "notes/index.html", context)

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("/login/")

    else:
        form = UserCreationForm()

    return render(request, "registration/register.html", {"form": form})