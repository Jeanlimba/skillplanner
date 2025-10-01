# planification/urls.py
from django.urls import path
from . import views

# planification/urls.py
urlpatterns = [
    path('', views.planification_formations, name='planification_formations'),
    path('creer/', views.creer_planification, name='creer_planification'),
    path('etape-informations/', views.etape_informations, name='etape_informations'),
    path('etape-qui/', views.etape_qui, name='etape_qui'),
    path('etape-objectifs/', views.etape_objectifs, name='etape_objectifs'),  # NOUVELLE ÉTAPE
    path('etape-par-qui/', views.etape_par_qui, name='etape_par_qui'),
    path('etape-programme/', views.etape_programme, name='etape_programme'),
    path('etape-evaluation/', views.etape_evaluation, name='etape_evaluation'),
    path('etape-cout/', views.etape_cout, name='etape_cout'),
    path('finaliser/', views.finaliser_planification, name='finaliser_planification'),
    path('<int:planification_id>/', views.detail_planification, name='detail_planification'),
    path('creer-employe-ajax/', views.creer_employe_ajax, name='creer_employe_ajax'),
]