import random, string
from django.shortcuts import render, redirect, get_object_or_404
from .models import Link

def home(request):
    if request.method == "POST":
        url = request.POST["url"]
        code = "".join(random.choices(string.ascii_letters + string.digits, k=6))
        link = Link.objects.create(original=url, short=code)
        return render(request, "home.html", {"short_url": request.build_absolute_uri("/" + code)})
    return render(request, "home.html")

def redirect_view(request, code):
    link = get_object_or_404(Link, short=code)
    return redirect(link.original)

