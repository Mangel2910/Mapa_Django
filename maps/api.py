# maps/api.py
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import UserLocationSerializer
from .models import UserLocation

import requests  # pip viene con requests? si no: pip install requests

OSRM_BASE = "https://router.project-osrm.org"  # servicio público

@api_view(["POST"])
def location_update(request):
    """
    Guardar ubicación en DB (opcional). Espera JSON: {session_id, latitude, longitude}
    """
    data = request.data
    serializer = UserLocationSerializer(data=data)
    if serializer.is_valid():
        serializer.save()
        return Response({"ok": True}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["POST"])
def route_proxy(request):
    """
    Proxy para obtener ruta desde OSRM (origen/destino enviados en body).
    Body: { "from": [lat,lng], "to": [lat,lng] }
    Devuelve geojson/polyline info de OSRM.
    """
    body = request.data
    try:
        fr = body["from"]  # [lat, lng]
        to = body["to"]
    except KeyError:
        return Response({"error": "body must contain 'from' and 'to' arrays"}, status=400)

    # OSRM espera lng,lat order
    coords = f"{fr[1]},{fr[0]};{to[1]},{to[0]}"
    url = f"{OSRM_BASE}/route/v1/driving/{coords}?overview=full&geometries=geojson&steps=true"
    r = requests.get(url, timeout=10)
    if r.status_code != 200:
        return Response({"error": "OSRM error", "details": r.text}, status=502)
    return Response(r.json())
