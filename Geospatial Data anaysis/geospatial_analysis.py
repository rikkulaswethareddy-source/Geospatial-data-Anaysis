import pandas as pd
import matplotlib.pyplot as plt
import folium

# Load dataset
data = pd.read_csv("sales_location_data.csv")

# Display dataset
print(data.head())

# Sales chart
plt.figure(figsize=(10,5))

plt.bar(data["Region"], data["Sales"])

plt.xticks(rotation=45)

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")

plt.show()

# Find expansion areas
expansion_areas = data[
    (data["DemandLevel"] == "High") &
    (data["StorePresence"] == "No")
]

print("\nBest Expansion Areas:")
print(expansion_areas)

# Create map
map = folium.Map(
    location=[20.5937, 78.9629],
    zoom_start=5
)

# Add markers
for index, row in data.iterrows():

    folium.Marker(
        location=[row["Latitude"], row["Longitude"]],
        popup=f"{row['Region']} - Sales: {row['Sales']}",
        tooltip=row["Region"]
    ).add_to(map)

# Highlight expansion areas
for index, row in expansion_areas.iterrows():

    folium.CircleMarker(
        location=[row["Latitude"], row["Longitude"]],
        radius=10,
        popup=f"Expansion Area: {row['Region']}",
        color="red",
        fill=True
    ).add_to(map)

# Save map
map.save("business_expansion_map.html")

print("\nMap Created Successfully!")