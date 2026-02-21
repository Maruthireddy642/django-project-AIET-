from django.contrib import admin
from django.urls import path
from app import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.index, name='home'),

    path('aiml_ds/', views.aiml_ds, name='aiml_ds'),
    path('civil/', views.civil, name='civil'),
    path('cse_ise/', views.cse_ise, name='cse_ise'),
    path('ece/', views.ece, name='ece'),
    path('eee/', views.eee, name='eee'),
    path('firstyear/', views.firstyear, name='firstyear'),
    path('mech/', views.mech, name='mech'),
]
