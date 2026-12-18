from django.urls import path
from . import views

urlpatterns = [
    path("health/", views.health, name="health"),
    path("api/ingredients/", views.ingredients_list, name="ingredients"),
    path("api/tacos/", views.taco_create, name="taco_create"),
]