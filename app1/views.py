from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import JoinForm, MoveForm
from .models import Game


@login_required
def home(request):
    game, created = Game.objects.get_or_create(user=request.user)

    if request.method == "POST":
        if request.POST.get("action") == "reset":
            game.reset()
            return redirect("home")

        form = MoveForm(request.POST, board=game.board)
        if form.is_valid():
            game.move(form.cleaned_data["src"], form.cleaned_data["dst"])
            # redirect so the inputs clear and refresh doesn't resend
            return redirect("home")
    else:
        form = MoveForm()

    return render(request, "home.html", {"rows": game.rows(), "form": form})


def history(request):
    return render(request, "history.html")


def rules(request):
    return render(request, "rules.html")


def about(request):
    return render(request, "about.html")


def join(request):
    if request.method == "POST":
        form = JoinForm(request.POST)
        if form.is_valid():
            form.save()
            # goes to "/" which sends you to login
            return redirect("home")
    else:
        form = JoinForm()

    return render(request, "join.html", {"form": form})
