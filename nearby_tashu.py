import sys
import math
import requests

url = "https://bikeapp.tashu.or.kr:50041/v1/openapi/station"


def get_bike_stations(API_KEY, latitude, longitude, count):
    try:
        headers = {"api-token": API_KEY}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        data = response.json()

        sorted_results = sorted(
            data.get("results", []),
            key=lambda x: distance_squared(
                {"x": latitude, "y": longitude}, {"x": x["x_pos"], "y": x["y_pos"]}
            ),
        )

        for station in sorted_results[: int(count)]:
            distance = round(
                flat_earth_distance(
                    {
                        "lat": latitude,
                        "lon": longitude,
                    },
                    {
                        "lat": station["x_pos"],
                        "lon": station["y_pos"],
                    },
                )
                * 1000
            )
            print(f"{station['name']} ({distance}m): {station['parking_count']}")

    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")


def distance_squared(p1, p2):
    return math.pow(float(p1["x"]) - float(p2["x"]), 2) + math.pow(
        float(p1["y"]) - float(p2["y"]), 2
    )


def flat_earth_distance(coord1, coord2):
    lat1, lon1 = float(coord1["lat"]), float(coord1["lon"])
    lat2, lon2 = float(coord2["lat"]), float(coord2["lon"])
    R = 6371

    lat1_rad = math.radians(lat1)
    lon1_rad = math.radians(lon1)
    lat2_rad = math.radians(lat2)
    lon2_rad = math.radians(lon2)

    dlat = lat2_rad - lat1_rad
    dlon = lon2_rad - lon1_rad

    avg_lat = (lat1_rad + lat2_rad) / 2

    distance = R * math.sqrt(dlat**2 + (math.cos(avg_lat) * dlon) ** 2)
    return distance


if __name__ == "__main__":
    get_bike_stations(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4])
