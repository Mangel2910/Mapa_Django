from django.shortcuts import render

def map_view(request):
    # Centro en Cota, Cundinamarca (coordenadas aproximadas)
    return render(request, "maps/map.html", {
        "cota_lat": 4.6949057,   # ajustar si quieres mayor exactitud
        "cota_lng": -74.2163306,
    })
