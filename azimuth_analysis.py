import math

# Site parameters from test.txt
SITE_NAME = "Boyds Corner"
CENTER_LAT = 39.503973
CENTER_LON = -75.684404
RADIUS_MILES = 0.5
SR_NAME = "BAYBERRY"

MILES_TO_KM = 1.60934
EARTH_RADIUS_KM = 6371.0

def bearing_to_point(lat1, lon1, lat2, lon2):
    """Calculate bearing from point 1 to point 2 in degrees (0=North)."""
    lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
    dlon = lon2 - lon1
    x = math.sin(dlon) * math.cos(lat2)
    y = math.cos(lat1) * math.sin(lat2) - math.sin(lat1) * math.cos(lat2) * math.cos(dlon)
    bearing = math.degrees(math.atan2(x, y))
    return (bearing + 360) % 360

def destination_point(lat, lon, bearing_deg, distance_miles):
    """Calculate destination coordinates given start, bearing, and distance."""
    d = distance_miles * MILES_TO_KM / EARTH_RADIUS_KM
    bearing = math.radians(bearing_deg)
    lat1 = math.radians(lat)
    lon1 = math.radians(lon)
    lat2 = math.asin(math.sin(lat1)*math.cos(d) + math.cos(lat1)*math.sin(d)*math.cos(bearing))
    lon2 = lon1 + math.atan2(math.sin(bearing)*math.sin(d)*math.cos(lat1),
                              math.cos(d) - math.sin(lat1)*math.sin(lat2))
    return math.degrees(lat2), math.degrees(lon2)

def haversine(lat1, lon1, lat2, lon2):
    """Distance in miles between two coordinates."""
    R = EARTH_RADIUS_KM / MILES_TO_KM
    lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = math.sin(dlat/2)**2 + math.cos(lat1)*math.cos(lat2)*math.sin(dlon/2)**2
    return 2 * R * math.asin(math.sqrt(a))

# --- Sector Configuration Options ---
# Standard telecom sector layouts
sector_configs = {
    "Omni (1 sector)":    [0],
    "2-Sector":           [0, 180],
    "3-Sector (standard)":[0, 120, 240],
    "3-Sector (alt)":     [30, 150, 270],
    "4-Sector":           [0, 90, 180, 270],
    "6-Sector":           [0, 60, 120, 180, 240, 300],
}

print("=" * 60)
print(f"  AZIMUTH & SECTOR ANALYSIS")
print(f"  Site   : {SITE_NAME} ({SR_NAME})")
print(f"  Center : {CENTER_LAT}, {CENTER_LON}")
print(f"  Radius : {RADIUS_MILES} miles")
print("=" * 60)

print("\n--- SECTOR CONFIGURATIONS ---")
for config_name, azimuths in sector_configs.items():
    beam_width = 360 / len(azimuths)
    print(f"\n  {config_name} (beamwidth ~{beam_width:.0f}°):")
    for az in azimuths:
        tip_lat, tip_lon = destination_point(CENTER_LAT, CENTER_LON, az, RADIUS_MILES)
        print(f"    Azimuth {az:>3}° → Edge point: {tip_lat:.6f}, {tip_lon:.6f}")

print("\n--- COVERAGE BOUNDARY POINTS (every 45°) ---")
print(f"  {'Azimuth':>8} | {'Latitude':>12} | {'Longitude':>12}")
print(f"  {'-'*8}-+-{'-'*12}-+-{'-'*12}")
for az in range(0, 360, 45):
    lat, lon = destination_point(CENTER_LAT, CENTER_LON, az, RADIUS_MILES)
    print(f"  {az:>7}° | {lat:>12.6f} | {lon:>12.6f}")

print("\n--- RECOMMENDED CONFIGURATION ---")
print("  3-Sector layout (most common for cellular/wireless):")
sectors = [
    ("North",     0,   "0° - 120°"),
    ("Southeast", 120, "120° - 240°"),
    ("Southwest", 240, "240° - 360°"),
]
for name, az, arc in sectors:
    tip_lat, tip_lon = destination_point(CENTER_LAT, CENTER_LON, az, RADIUS_MILES)
    print(f"    Sector {name:<12}: Azimuth {az:>3}°, Arc {arc}, Tip → {tip_lat:.6f}, {tip_lon:.6f}")

print("\n--- KML OUTPUT (paste into Google Earth) ---")
print('<?xml version="1.0" encoding="UTF-8"?>')
print('<kml xmlns="http://www.opengis.net/kml/2.2">')
print('  <Document>')
print(f'    <name>{SITE_NAME} Coverage</name>')
# Center placemark
print(f'''    <Placemark>
      <name>{SITE_NAME} (Site)</name>
      <Point><coordinates>{CENTER_LON},{CENTER_LAT},0</coordinates></Point>
    </Placemark>''')
# Coverage circle polygon
coords = ""
for az in range(0, 361, 10):
    lat, lon = destination_point(CENTER_LAT, CENTER_LON, az, RADIUS_MILES)
    coords += f"      {lon},{lat},0\n"
print(f'''    <Placemark>
      <name>Coverage Area ({RADIUS_MILES} mi)</name>
      <Polygon><outerBoundaryIs><LinearRing>
        <coordinates>
{coords}        </coordinates>
      </LinearRing></outerBoundaryIs></Polygon>
    </Placemark>''')
# Sector lines
for name, az, arc in sectors:
    tip_lat, tip_lon = destination_point(CENTER_LAT, CENTER_LON, az, RADIUS_MILES)
    print(f'''    <Placemark>
      <name>Sector {name} ({az}°)</name>
      <LineString><coordinates>
        {CENTER_LON},{CENTER_LAT},0
        {tip_lon},{tip_lat},0
      </coordinates></LineString>
    </Placemark>''')
print('  </Document>')
print('</kml>')
print("\n" + "=" * 60)
print("  Run this script and save KML output to a .kml file")
print("  to visualize in Google Earth Pro.")
print("=" * 60)
