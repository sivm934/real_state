import requests
import pandas as pd
import time

rows = []
for sector in range(1, 116):
    url = f"https://nominatim.openstreetmap.org/search?format=json&q=Sector {sector}, Gurgaon, India"
    response = requests.get(url, headers={"User-Agent": "my-app"})
    data = response.json()
    
    if data:
        lat, lon = data[0]["lat"], data[0]["lon"]
        rows.append({"Sector": f"Sector {sector}", "Latitude": lat, "Longitude": lon})
    else:
        rows.append({"Sector": f"Sector {sector}", "Latitude": None, "Longitude": None})
    
    time.sleep(1)  # avoid rate limit

df = pd.DataFrame(rows)
df.to_csv("gurgaon_sectors_coordinates.csv", index=False)
print("✅ Coordinates saved")
