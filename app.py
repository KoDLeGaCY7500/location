from flask import Flask, render_template, request, jsonify
from geopy.geocoders import Nominatim

app = Flask(__name__)

# Initialize Nominatim geolocator (OpenStreetMap)
geolocator = Nominatim(user_agent="locate_me_app")
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/geocode", methods=["POST"])
def geocode():
    location_name = request.json.get("location")
    if not location_name:
        return jsonify({"error": "Location is required"}), 400

    # Geocoding using Geopy (OpenStreetMap)
    result = geolocator.geocode(location_name)
    if result:
        return jsonify({
            "latitude": result.latitude,
            "longitude": result.longitude,
            "display_name": result.address
        })
    else:
        return jsonify({"error": "Location not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)
