from django.urls import path
from . import views

urlpatterns = [
    path(route="", view=views.index, name="index"),
    path(route="users/", view=views.UserAPI.as_view(), name="users"),
    path(route="token/", view=views.GET_TOKEN, name="token"),
]
