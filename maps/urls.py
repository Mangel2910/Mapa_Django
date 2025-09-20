from django.urls import path
from . import views
from . import api

urlpatterns = [
    path("", views.map_view, name="map"),
    path("api/location/", api.location_update, name="api_location"),
    path("api/route/", api.route_proxy, name="api_route"),
]
