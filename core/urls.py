from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

# vue simple pour rediriger la racine vers account/
def redirect_to_account(request):
    return redirect('account_detail')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', redirect_to_account),  # <- redirection depuis /
    path('', include('core.urls')),
]