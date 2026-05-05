from django.contrib import admin
from django.urls import path, include  # copilot reminded me to import include!

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('zindua.urls')),  # all our app routes go through zindua/urls.py
]