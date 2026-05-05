from django.urls import path
from . import views  # copilot suggested using relative import here

# app_name helps with namespacing - so we use 'zindua:home' in templates
app_name = 'zindua'

urlpatterns = [
    path('', views.home, name='home'),                    # http://localhost:8000/
    path('about/', views.about, name='about'),            # http://localhost:8000/about/
    path('programmes/', views.programmes, name='programmes'),  # http://localhost:8000/programmes/
    path('contact/', views.contact, name='contact'),      # http://localhost:8000/contact/
]
