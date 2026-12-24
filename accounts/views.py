# Create your views here.
from django.shortcuts import render

def login_page(request):
    return render(request, 'accounts/login.html')
def student_dashboard(request):
    return render(request, 'dashboard_base.html')
