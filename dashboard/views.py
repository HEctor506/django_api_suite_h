from django.shortcuts import render
from django.contrib.auth.decorators import login_required, permission_required


@login_required
@permission_required('dashboard.index_viewer', raise_exception=True)
def index(request):
    data = {
        "title": "Dashboard",
    }
    return render(request, "dashboard/index.html", data)
