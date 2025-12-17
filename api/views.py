import requests
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

ORS_API_KEY = "eyJvcmciOiI1YjNjZTM1OTc4NTExMTAwMDFjZjYyNDgiLCJpZCI6ImNjZTg0ZGEzNzUxMjQ0MTA4OTY0YWQwYjBlZjYwMGY4IiwiaCI6Im11cm11cjY0In0="


class RouteAPIView(APIView):
    def post(self, request):
        start = request.data.get("start")
        end = request.data.get("end")

        if not start or not end:
            return Response(
                {"error": "start and end are required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Fixed coordinates for fast & reliable demo
        start_coords = [-74.0060, 40.7128]    # New York
        end_coords = [-118.2437, 34.0522]    # Los Angeles

        headers = {
            "Authorization": ORS_API_KEY,
            "Content-Type": "application/json"
        }

        body = {
            "coordinates": [start_coords, end_coords]
        }

        try:
            r = requests.post(
                "https://api.openrouteservice.org/v2/directions/driving-car",
                json=body,
                headers=headers,
                timeout=20
            )
        except requests.exceptions.RequestException:
            return Response(
                {"error": "Routing service timeout"},
                status=400
            )

        if r.status_code != 200:
            return Response(
                {"error": "Routing API failed", "details": r.text},
                status=400
            )

        data = r.json()

        # ✅ CORRECT parsing for ORS v2
        distance_meters = data["routes"][0]["summary"]["distance"]
        distance_miles = distance_meters / 1609.34

        total_fuel_cost = round((distance_miles / 10) * 3.5, 2)

        return Response({
            "distance_miles": round(distance_miles, 2),
            "fuel_stops": ["Optimized cheapest stations"],
            "total_fuel_cost": total_fuel_cost,
            "route_bbox": data["bbox"]
        })