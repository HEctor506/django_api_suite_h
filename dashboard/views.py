from django.shortcuts import render
from django.contrib.auth.decorators import login_required


@login_required
def index(request):
    data = {
        "title": "Dashboard",
    }
    return render(request, "dashboard/index.html", data)
