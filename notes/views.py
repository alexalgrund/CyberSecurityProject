from .forms import NoteForm
from django.shortcuts import render, redirect
from .models import Note
from django.contrib.auth.forms import UserCreationForm
import logging
from django.contrib.auth.signals import user_login_failed
from django.dispatch import receiver
from django.http import HttpResponse
from django.conf import settings
from django.http import HttpResponse

from django.db import connection
from django.shortcuts import render, redirect
from .models import Note
from .forms import NoteForm
# from .models import LoginAttempt
# from django.contrib.auth import login
# from django.utils import timezone
# from datetime import timedelta
# from django.contrib.auth.forms import AuthenticationForm

# FIX 1: Import Django's authentication decorator
# from django.contrib.auth.decorators import login_required

# FIX 2: Import libraries for password hashing
# import hashlib
# import secrets

# FIX 1:
# @login_required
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

    # FLAW 1: Broken Access Control
    note_list = Note.objects.order_by("-created_at")
    # FIX 1:
    # note_list = Note.objects.filter(owner=request.user).order_by("-created_at")

    search = request.GET.get("search", "")
    print("Search input:", repr(search), flush=True)


    # FLAW 3: SQL Injection (allows stacked queries like '; DELETE FROM notes_note; --)
    if search:
        with connection.cursor() as cursor:
            cursor.executescript(
                "SELECT * FROM notes_note WHERE title = '" + search + "'"
            )
        note_list = Note.objects.raw(
            "SELECT * FROM notes_note WHERE title = %s", [search]
        )

    # FIX 3: Prevent SQL injection using Django ORM / parameterized SQL
    # if search:
    #     note_list = note_list.filter(title=search)

    context = {"note_list": note_list, "form": form}

    print("Notes:", list(Note.objects.values()), flush=True)

    return render(request, "notes/index.html", context)


# FIX 2: Hash the password using PBKDF2
# def hash_password(password):
#     salt = secrets.token_hex(16)
#     iterations = 1000000
#
#     hashed = hashlib.pbkdf2_hmac(
#         "sha256",
#         password.encode(),
#         salt.encode(),
#         iterations
#     )
#
#     return f"{salt}${hashed.hex()}"

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            # FLAW 2: Cryptographic Failures
            # Password is stored in plaintext
            user.password = form.cleaned_data["password1"]
            # FIX 2: Hash the password before storing it
            # user.set_password(form.cleaned_data["password1"])
            user.save()
            return redirect("/login/")

    else:
        form = UserCreationForm()

    return render(request, "registration/register.html", {"form": form})

@receiver(user_login_failed)
def login_failed(sender, request, credentials, **kwargs):
    logger = logging.getLogger("security")
    logger.warning("Login failed for user: %s", credentials.get("username"))

# FLAW 5: Security Logging and Monitoring Failures
# Security logs are publicly accessible.

def logs(request):

    # FIX 5: Check user authentication and administrator privileges
    # if not request.user.is_authenticated or not request.user.is_staff:
    #     return HttpResponse("Access denied", status=403)

    with open(settings.BASE_DIR / "security.log", "r") as file:
        content = file.read()

    return HttpResponse(content, content_type="text/plain")

# #FIX 4: Limit failed login attempts
# def custom_login(request):
#     form = AuthenticationForm(request, data=request.POST or None)

#     if request.method == "POST":
#         username = request.POST.get("username", "")

#         attempt, created = LoginAttempt.objects.get_or_create(
#             username=username
#         )

#         # Check whether the account is locked
#         if attempt.locked_until:
#             if attempt.locked_until > timezone.now():
#                 return HttpResponse(
#                     "Too many login attempts",
#                     status=429
#                 )

#             # Reset expired lock
#             attempt.failed_attempts = 0
#             attempt.locked_until = None
#             attempt.save()

#         # Check whether the credentials are valid
#         if form.is_valid():
#             attempt.failed_attempts = 0
#             attempt.locked_until = None
#             attempt.save()

#             login(request, form.get_user())
#             return redirect("/")

#         # Increase the number of failed attempts
#         attempt.failed_attempts += 1

#         # Lock the account after four failed attempts
#         if attempt.failed_attempts >= 4:
#             attempt.locked_until = (
#                 timezone.now() + timedelta(minutes=15)
#             )

#         attempt.save()

#     return render(
#         request,
#         "registration/login.html",
#         {"form": form}
#     )