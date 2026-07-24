from django.shortcuts import render


def index(request):
    data = {
        "title": "Dashboard",
    }
    return render(request, "dashboard/index.html", data)
