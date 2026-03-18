from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", include("app.urls")),
    path("api/v1.0.0/", include("api.urls")),
]
