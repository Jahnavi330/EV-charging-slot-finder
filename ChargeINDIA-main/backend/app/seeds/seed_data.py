from datetime import datetime, timezone, timedelta
from typing import List, Dict, Any

# Major City Center Reference Coordinates for Distance Sorting & Center Snap
CITY_CENTERS: Dict[str, Dict[str, float]] = {
    "All India": {"lat": 20.5937, "lng": 78.9629},
    "Bengaluru": {"lat": 12.9716, "lng": 77.5946},
    "Delhi NCR": {"lat": 28.6139, "lng": 77.2090},
    "Mumbai": {"lat": 19.0760, "lng": 72.8777},
    "Hyderabad": {"lat": 17.3850, "lng": 78.4867},
    "Pune": {"lat": 18.5204, "lng": 73.8567},
    "Chennai": {"lat": 13.0827, "lng": 80.2707},
    "Kolkata": {"lat": 22.5726, "lng": 88.3639},
    "Ahmedabad": {"lat": 23.0225, "lng": 72.5714},
    "Jaipur": {"lat": 26.9124, "lng": 75.7873},
    "Kochi": {"lat": 9.9312, "lng": 76.2673},
    "Chandigarh": {"lat": 30.7333, "lng": 76.7794},
    "Lucknow": {"lat": 26.8467, "lng": 80.9462},
    "Goa": {"lat": 15.4909, "lng": 73.8278},
    "Expressways": {"lat": 12.7209, "lng": 77.2798}
}

# Synonyms for Metropolitan Regions to ensure comprehensive query matches
METRO_REGION_SYNONYMS: Dict[str, List[str]] = {
    "Delhi NCR": ["Delhi NCR", "Delhi", "New Delhi", "Gurugram", "Gurgaon", "Noida", "Greater Noida", "Faridabad", "Ghaziabad", "Manesar"],
    "Mumbai": ["Mumbai", "Navi Mumbai", "Thane", "Kalyan", "Mira Bhayandar", "Belapur", "Vashi", "Kharghar"],
    "Bengaluru": ["Bengaluru", "Bangalore", "Electronic City", "Whitefield", "Devanahalli", "Yelahanka", "Kengeri"],
    "Hyderabad": ["Hyderabad", "Secunderabad", "Cyberabad", "Shamshabad", "Gachibowli", "Madhapur", "Hitec City"],
    "Pune": ["Pune", "Pimpri-Chinchwad", "Hinjawadi", "Wakad", "Baner", "Kharadi"],
    "Chennai": ["Chennai", "Tambaram", "Avadi", "Kanchipuram", "Guindy", "OMR", "Velachery"],
    "Kolkata": ["Kolkata", "Howrah", "New Town", "Salt Lake", "Bidhannagar", "Rajarhat"],
    "Ahmedabad": ["Ahmedabad", "Gandhinagar", "GIFT City", "Sanand"],
    "Chandigarh": ["Chandigarh", "Mohali", "Panchkula", "Zirakpur"],
    "Goa": ["Goa", "Panjim", "Margao", "Vasco", "Mapusa", "Candolim", "Calangute", "Anjuna", "Porvorim"],
    "Kochi": ["Kochi", "Cochin", "Ernakulam", "Kakkanad", "Edappally", "Aluva", "Angamaly"],
    "Lucknow": ["Lucknow"],
    "Jaipur": ["Jaipur", "Amer", "Sitapura"],
    "Expressways": ["Expressways", "Highways", "NH48", "NH44", "NH65", "NH275", "Samruddhi", "Yamuna Expressway", "NE1"]
}

def create_seed_stations() -> List[Dict[str, Any]]:
    now = datetime.now(timezone.utc)
    raw_stations = [
    {
        "id": "st-ben-01",
        "name": "Tata Power - MG Road Metro Superhub",
        "operator": "Tata Power",
        "lat": 12.9756,
        "lng": 77.6066,
        "address": "Under MG Road Metro Station, Trinity Circle",
        "landmark": "MG Road Metro Gate 2",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560097",
        "rating": 4.6,
        "reviewCount": 37,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 150.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:19:25.324671+00:00",
            "freshnessScore": 87.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-02",
        "name": "Tata Power - Indiranagar 100ft Rd Hub",
        "operator": "Tata Power",
        "lat": 12.9784,
        "lng": 77.6408,
        "address": "Plot 742, 100 Feet Rd, HAL 2nd Stage",
        "landmark": "Near 12th Main Junction",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560021",
        "rating": 4.8,
        "reviewCount": 117,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:31:25.324671+00:00",
            "freshnessScore": 96.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-03",
        "name": "Ather Grid - Indiranagar 12th Main Cafe Grid",
        "operator": "Ather Grid",
        "lat": 12.9712,
        "lng": 77.6415,
        "address": "12th Main Road, Indiranagar",
        "landmark": "Opposite Third Wave Coffee",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560036",
        "rating": 4.5,
        "reviewCount": 222,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Ather Grid",
                "powerKw": 3.3,
                "totalCount": 4,
                "availableCount": 2,
                "pricePerKwh": 0.0,
                "pricePerMin": 1.0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:03:25.324671+00:00",
            "freshnessScore": 74.4,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-04",
        "name": "Ather Grid - Koramangala 80ft Road Fast Hub",
        "operator": "Ather Grid",
        "lat": 12.9352,
        "lng": 77.6245,
        "address": "80 Feet Road, 4th Block, Koramangala",
        "landmark": "Opposite Sony World Signal",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560012",
        "rating": 4.8,
        "reviewCount": 194,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Ather Grid",
                "powerKw": 3.3,
                "totalCount": 4,
                "availableCount": 2,
                "pricePerKwh": 0.0,
                "pricePerMin": 1.0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 2,
            "lastReportedAt": "2026-08-16T06:55:25.324671+00:00",
            "freshnessScore": 68.0,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-05",
        "name": "Statiq - Koramangala Forum Mall Superhub",
        "operator": "Statiq",
        "lat": 12.9348,
        "lng": 77.6111,
        "address": "Nexus Koramangala Mall, Hosur Road",
        "landmark": "Basement Parking B2",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560033",
        "rating": 4.9,
        "reviewCount": 233,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 120.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:27:25.324671+00:00",
            "freshnessScore": 93.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-06",
        "name": "ChargeZone - Whitefield ITPL Main Gate Hub",
        "operator": "ChargeZone",
        "lat": 12.9866,
        "lng": 77.7311,
        "address": "ITPL Main Road, Pattandur Agrahara",
        "landmark": "Near ITPL Gate 2",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560028",
        "rating": 4.8,
        "reviewCount": 136,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:13:25.324671+00:00",
            "freshnessScore": 82.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-07",
        "name": "Tata Power - Whitefield Nexus Shantiniketan",
        "operator": "Tata Power",
        "lat": 12.9882,
        "lng": 77.7289,
        "address": "Thigalarapalya, Krishnarajapura, Whitefield",
        "landmark": "Lower Ground Parking",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560012",
        "rating": 4.7,
        "reviewCount": 121,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:27:25.324671+00:00",
            "freshnessScore": 93.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-08",
        "name": "Jio-bp pulse - Whitefield ECC Road Fast Charge",
        "operator": "Jio-bp pulse",
        "lat": 12.9698,
        "lng": 77.7499,
        "address": "ECC Road, Inner Circle Whitefield",
        "landmark": "Near Deens Academy",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560029",
        "rating": 4.9,
        "reviewCount": 219,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:00:25.324671+00:00",
            "freshnessScore": 72.0,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-09",
        "name": "Jio-bp pulse - Electronic City Phase 1 Infosys Gate",
        "operator": "Jio-bp pulse",
        "lat": 12.8452,
        "lng": 77.6602,
        "address": "Electronic City Phase 1, Hosur Road",
        "landmark": "Opposite Infosys Gate 6",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560075",
        "rating": 4.7,
        "reviewCount": 157,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:04:25.324671+00:00",
            "freshnessScore": 75.2,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-10",
        "name": "Tata Power - Electronic City Phase 2 Tech Hub",
        "operator": "Tata Power",
        "lat": 12.8398,
        "lng": 77.6854,
        "address": "Tech Mahindra SEZ Road, E-City Phase 2",
        "landmark": "Near Tech Mahindra Gate",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560084",
        "rating": 4.7,
        "reviewCount": 168,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:12:25.324671+00:00",
            "freshnessScore": 81.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-11",
        "name": "Zeon Charging - HSR Layout Sector 1 Hub",
        "operator": "Zeon Charging",
        "lat": 12.9116,
        "lng": 77.6388,
        "address": "27th Main Rd, Sector 1, HSR Layout",
        "landmark": "Near HSR Police Station",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560069",
        "rating": 4.6,
        "reviewCount": 106,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:20:25.324671+00:00",
            "freshnessScore": 88.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-12",
        "name": "BESCOM - HSR Layout Sector 4 BDA Complex",
        "operator": "BESCOM",
        "lat": 12.9165,
        "lng": 77.648,
        "address": "14th Main Rd, Sector 4, HSR Layout",
        "landmark": "BDA Complex Parking",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560057",
        "rating": 4.6,
        "reviewCount": 194,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 8.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:03:25.324671+00:00",
            "freshnessScore": 74.4,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-13",
        "name": "Statiq - HSR Layout Sector 7 24th Main",
        "operator": "Statiq",
        "lat": 12.908,
        "lng": 77.6495,
        "address": "24th Main Road, Sector 7, HSR Layout",
        "landmark": "Near Sector 7 Park",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560018",
        "rating": 4.9,
        "reviewCount": 185,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:55:25.324671+00:00",
            "freshnessScore": 68.0,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-14",
        "name": "Tata Power - Bellandur Ecospace Fast Hub",
        "operator": "Tata Power",
        "lat": 12.926,
        "lng": 77.6833,
        "address": "Outer Ring Road, Bellandur",
        "landmark": "Rmz Ecospace Business Park",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560044",
        "rating": 4.4,
        "reviewCount": 66,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:07:25.324671+00:00",
            "freshnessScore": 77.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-15",
        "name": "ChargeZone - Sarjapur Road Total Mall Hub",
        "operator": "ChargeZone",
        "lat": 12.9188,
        "lng": 77.6715,
        "address": "Sarjapur Main Road, Kaikondrahalli",
        "landmark": "Near Motherhood Hospital",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560074",
        "rating": 4.5,
        "reviewCount": 116,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:16:25.324671+00:00",
            "freshnessScore": 84.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-16",
        "name": "Kazam - Marathahalli Bridge Junction",
        "operator": "Kazam",
        "lat": 12.9562,
        "lng": 77.7011,
        "address": "Outer Ring Rd, Marathahalli",
        "landmark": "Near Kalamandir Junction",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560010",
        "rating": 4.7,
        "reviewCount": 176,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 30.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 16.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:51:25.324671+00:00",
            "freshnessScore": 64.8,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-17",
        "name": "BESCOM - Malleshwaram 8th Cross Hub",
        "operator": "BESCOM",
        "lat": 12.9988,
        "lng": 77.5711,
        "address": "8th Cross Rd, Malleshwaram",
        "landmark": "Near Margosa Road Junction",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560031",
        "rating": 4.6,
        "reviewCount": 236,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 8.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 1,
            "lastReportedAt": "2026-08-16T06:58:25.324671+00:00",
            "freshnessScore": 70.4,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-18",
        "name": "Statiq - Rajajinagar Orion Mall Superhub",
        "operator": "Statiq",
        "lat": 13.0112,
        "lng": 77.555,
        "address": "Brigade Gateway, 26/1 Dr Rajkumar Rd",
        "landmark": "P3 Parking Orion Mall",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560019",
        "rating": 4.9,
        "reviewCount": 133,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 120.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 2,
            "lastReportedAt": "2026-08-16T07:06:25.324671+00:00",
            "freshnessScore": 76.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-19",
        "name": "Tata Power - Hebbal Esteem Mall Fast Hub",
        "operator": "Tata Power",
        "lat": 13.045,
        "lng": 77.5911,
        "address": "Esteem Mall, Bellary Road, Hebbal",
        "landmark": "Opposite Hebbal Flyover",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560097",
        "rating": 4.9,
        "reviewCount": 229,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:30:25.324671+00:00",
            "freshnessScore": 96.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-20",
        "name": "ChargeZone - Manyata Tech Park Gate 1 Hub",
        "operator": "ChargeZone",
        "lat": 13.0489,
        "lng": 77.6215,
        "address": "Outer Ring Road, Manyata Tech Park",
        "landmark": "Gate 1 Parking Zone",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560029",
        "rating": 4.7,
        "reviewCount": 219,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:51:25.324671+00:00",
            "freshnessScore": 64.8,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-21",
        "name": "Tata Power - Manyata Tech Park Gate 5 Express",
        "operator": "Tata Power",
        "lat": 13.055,
        "lng": 77.618,
        "address": "Thanisandra Main Road, Manyata Phase 2",
        "landmark": "Gate 5 Commercial Block",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560061",
        "rating": 4.5,
        "reviewCount": 72,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:24:25.324671+00:00",
            "freshnessScore": 91.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-22",
        "name": "Jio-bp pulse - Yelahanka New Town Fast Hub",
        "operator": "Jio-bp pulse",
        "lat": 13.1007,
        "lng": 77.5963,
        "address": "Major Sandeep Unnikrishnan Rd, Yelahanka",
        "landmark": "Near NES Office",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560092",
        "rating": 4.9,
        "reviewCount": 64,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:03:25.324671+00:00",
            "freshnessScore": 74.4,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-23",
        "name": "Zeon Charging - Devanahalli KIA Airport Trumpet Hub",
        "operator": "Zeon Charging",
        "lat": 13.205,
        "lng": 77.708,
        "address": "Airport Approach Rd, Devanahalli",
        "landmark": "Near Trumpet Toll Flyover",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560018",
        "rating": 4.8,
        "reviewCount": 108,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:22:25.324671+00:00",
            "freshnessScore": 89.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-24",
        "name": "Tata Power - Kempegowda Intl Airport T1 Hub",
        "operator": "Tata Power",
        "lat": 13.1986,
        "lng": 77.7066,
        "address": "Terminal 1 P4 Parking, KIA",
        "landmark": "EV Lounge Airport Terminal 1",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560015",
        "rating": 4.6,
        "reviewCount": 79,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:59:25.324671+00:00",
            "freshnessScore": 71.2,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-25",
        "name": "Statiq - Kempegowda Intl Airport T2 Hub",
        "operator": "Statiq",
        "lat": 13.195,
        "lng": 77.712,
        "address": "Terminal 2 Multi-Level Car Parking",
        "landmark": "Level 1 Fast Bay",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560057",
        "rating": 4.6,
        "reviewCount": 69,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:19:25.324671+00:00",
            "freshnessScore": 87.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-26",
        "name": "BESCOM - Jayanagar 4th Block Complex",
        "operator": "BESCOM",
        "lat": 12.9298,
        "lng": 77.5833,
        "address": "10th Main Rd, 4th Block, Jayanagar",
        "landmark": "Jayanagar BDA Shopping Complex",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560064",
        "rating": 4.7,
        "reviewCount": 196,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 8.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:10:25.324671+00:00",
            "freshnessScore": 80.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-27",
        "name": "Tata Power - JP Nagar 6th Phase Ring Road",
        "operator": "Tata Power",
        "lat": 12.9066,
        "lng": 77.5788,
        "address": "24th Main Road, JP Nagar 6th Phase",
        "landmark": "Near Sarakki Signal",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560072",
        "rating": 4.6,
        "reviewCount": 94,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:04:25.324671+00:00",
            "freshnessScore": 75.2,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-28",
        "name": "BESCOM - Banashankari BDA Complex Hub",
        "operator": "BESCOM",
        "lat": 12.925,
        "lng": 77.558,
        "address": "24th Cross, Banashankari 2nd Stage",
        "landmark": "BDA Complex Ground Parking",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560078",
        "rating": 4.7,
        "reviewCount": 81,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 8.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:18:25.324671+00:00",
            "freshnessScore": 86.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-29",
        "name": "Ather Grid - BTM Layout 2nd Stage Hub",
        "operator": "Ather Grid",
        "lat": 12.915,
        "lng": 77.61,
        "address": "Outer Ring Road, BTM 2nd Stage",
        "landmark": "Near Udupi Garden Signal",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560038",
        "rating": 4.8,
        "reviewCount": 207,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Ather Grid",
                "powerKw": 3.3,
                "totalCount": 4,
                "availableCount": 3,
                "pricePerKwh": 0.0,
                "pricePerMin": 1.0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:32:25.324671+00:00",
            "freshnessScore": 97.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-30",
        "name": "Statiq - Bannerghatta Road Vega City Mall",
        "operator": "Statiq",
        "lat": 12.9088,
        "lng": 77.601,
        "address": "Vega City Mall, Bannerghatta Main Rd",
        "landmark": "Basement 2 Fast Bay",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560031",
        "rating": 4.9,
        "reviewCount": 214,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:02:25.324671+00:00",
            "freshnessScore": 73.6,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-31",
        "name": "Tata Power - Bannerghatta Road Meenakshi Mall",
        "operator": "Tata Power",
        "lat": 12.8755,
        "lng": 77.5955,
        "address": "Royal Meenakshi Mall, Hulimavu",
        "landmark": "Lower Ground Parking",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560073",
        "rating": 4.5,
        "reviewCount": 64,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:55:25.324671+00:00",
            "freshnessScore": 68.0,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-32",
        "name": "ChargeZone - Domlur Dell EGL Business Hub",
        "operator": "ChargeZone",
        "lat": 12.955,
        "lng": 77.645,
        "address": "Embassy GolfLinks, Domlur",
        "landmark": "Intermediate Ring Rd Gate 1",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560072",
        "rating": 4.8,
        "reviewCount": 162,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:24:25.324671+00:00",
            "freshnessScore": 91.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-33",
        "name": "Kazam - HAL Airport Road Fast Stop",
        "operator": "Kazam",
        "lat": 12.9599,
        "lng": 77.665,
        "address": "Old Airport Road, Kodihalli",
        "landmark": "Near Leela Palace",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560047",
        "rating": 4.7,
        "reviewCount": 102,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 30.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 16.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:32:25.324671+00:00",
            "freshnessScore": 97.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-34",
        "name": "BESCOM - Yeshwanthpur Metro Hub",
        "operator": "BESCOM",
        "lat": 13.0233,
        "lng": 77.5499,
        "address": "Tumkur Road, Yeshwanthpur",
        "landmark": "Metro Station Ground Lot",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560073",
        "rating": 4.6,
        "reviewCount": 229,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 8.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:32:25.324671+00:00",
            "freshnessScore": 97.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-35",
        "name": "Tata Power - Peenya 2nd Stage Industrial Hub",
        "operator": "Tata Power",
        "lat": 13.038,
        "lng": 77.518,
        "address": "Peenya Industrial Area 2nd Stage",
        "landmark": "Near NTTF Circle",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560056",
        "rating": 4.7,
        "reviewCount": 49,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:51:25.324671+00:00",
            "freshnessScore": 64.8,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-36",
        "name": "BESCOM - Kengeri Satellite Town Hub",
        "operator": "BESCOM",
        "lat": 12.915,
        "lng": 77.485,
        "address": "Mysore Road, Kengeri",
        "landmark": "Near Kengeri Bus Terminal",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560031",
        "rating": 4.8,
        "reviewCount": 115,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 8.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:17:25.324671+00:00",
            "freshnessScore": 85.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-37",
        "name": "Ather Grid - Vijayanagar Club Road Hub",
        "operator": "Ather Grid",
        "lat": 12.969,
        "lng": 77.535,
        "address": "Chord Road, Vijayanagar",
        "landmark": "Near Vijayanagar Water Tank",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560054",
        "rating": 4.6,
        "reviewCount": 185,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Ather Grid",
                "powerKw": 3.3,
                "totalCount": 4,
                "availableCount": 3,
                "pricePerKwh": 0.0,
                "pricePerMin": 1.0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 1,
            "lastReportedAt": "2026-08-16T07:23:25.324671+00:00",
            "freshnessScore": 90.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-38",
        "name": "Tata Power - Nagavara Bhartiya City Hub",
        "operator": "Tata Power",
        "lat": 13.068,
        "lng": 77.635,
        "address": "Thanisandra Main Rd, Bhartiya City",
        "landmark": "Near The Leela Bhartiya City",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560060",
        "rating": 4.9,
        "reviewCount": 50,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:03:25.324671+00:00",
            "freshnessScore": 74.4,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-39",
        "name": "Jio-bp pulse - Sahakarnagar 60ft Road",
        "operator": "Jio-bp pulse",
        "lat": 13.062,
        "lng": 77.585,
        "address": "60 Feet Road, Sahakarnagar",
        "landmark": "Near Kodigehalli Signal",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560095",
        "rating": 4.4,
        "reviewCount": 235,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:10:25.324671+00:00",
            "freshnessScore": 80.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-40",
        "name": "Zeon Charging - Brookefield IT Corridor Hub",
        "operator": "Zeon Charging",
        "lat": 12.965,
        "lng": 77.718,
        "address": "ITPL Main Road, Brookefield",
        "landmark": "Near Cosmos Mall",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560015",
        "rating": 4.6,
        "reviewCount": 147,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:11:25.324671+00:00",
            "freshnessScore": 80.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-41",
        "name": "Statiq - Varthur Gunjur Fast Charge",
        "operator": "Statiq",
        "lat": 12.938,
        "lng": 77.745,
        "address": "Varthur Main Road, Gunjur",
        "landmark": "Near Varthur Police Station",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560062",
        "rating": 4.5,
        "reviewCount": 109,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:54:25.324671+00:00",
            "freshnessScore": 67.19999999999999,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-42",
        "name": "Tata Power - Bommasandra Industrial Area",
        "operator": "Tata Power",
        "lat": 12.815,
        "lng": 77.688,
        "address": "Hosur Main Road, Bommasandra",
        "landmark": "Near Narayana Hrudayalaya",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560024",
        "rating": 4.6,
        "reviewCount": 220,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:04:25.324671+00:00",
            "freshnessScore": 75.2,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-43",
        "name": "Tata Power - Richmond Circle Town Hall Hub",
        "operator": "Tata Power",
        "lat": 12.964,
        "lng": 77.598,
        "address": "Richmond Road, Langford Town",
        "landmark": "Near Richmond Flyover",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560081",
        "rating": 4.5,
        "reviewCount": 192,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 2,
            "lastReportedAt": "2026-08-16T07:17:25.324671+00:00",
            "freshnessScore": 85.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-44",
        "name": "Ather Grid - Basavanagudi Gandhi Bazaar",
        "operator": "Ather Grid",
        "lat": 12.942,
        "lng": 77.572,
        "address": "Gandhi Bazaar Main Rd, Basavanagudi",
        "landmark": "Near DVG Road",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560045",
        "rating": 4.8,
        "reviewCount": 86,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Ather Grid",
                "powerKw": 3.3,
                "totalCount": 4,
                "availableCount": 2,
                "pricePerKwh": 0.0,
                "pricePerMin": 1.0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 1,
            "lastReportedAt": "2026-08-16T07:27:25.324671+00:00",
            "freshnessScore": 93.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ben-45",
        "name": "BESCOM - Kanakapura Road Metro Hub",
        "operator": "BESCOM",
        "lat": 12.895,
        "lng": 77.568,
        "address": "Kanakapura Main Road, Doddakallasandra",
        "landmark": "Near Metro Pillar 185",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560057",
        "rating": 4.7,
        "reviewCount": 34,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 8.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:00:25.324671+00:00",
            "freshnessScore": 72.0,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-01",
        "name": "Tata Power - Connaught Place Outer Circle Hub",
        "operator": "Tata Power",
        "lat": 28.6328,
        "lng": 77.2197,
        "address": "Block F, Radial Road 1, Connaught Place",
        "landmark": "Near Shivaji Stadium Metro",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110035",
        "rating": 4.7,
        "reviewCount": 162,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:06:25.324671+00:00",
            "freshnessScore": 76.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-02",
        "name": "Statiq - Connaught Place Regal Building",
        "operator": "Statiq",
        "lat": 28.6295,
        "lng": 77.2155,
        "address": "Regal Building, Sansad Marg, CP",
        "landmark": "Near Madame Tussauds",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110080",
        "rating": 4.6,
        "reviewCount": 165,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:30:25.324671+00:00",
            "freshnessScore": 96.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-03",
        "name": "Tata Power - Khan Market VIP EV Plaza",
        "operator": "Tata Power",
        "lat": 28.6002,
        "lng": 77.2272,
        "address": "Prithviraj Market, Khan Market",
        "landmark": "Near Khan Market Metro Gate 1",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110045",
        "rating": 4.7,
        "reviewCount": 135,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:12:25.324671+00:00",
            "freshnessScore": 81.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-04",
        "name": "Tata Power - Chanakyapuri Diplomatic Enclave",
        "operator": "Tata Power",
        "lat": 28.595,
        "lng": 77.185,
        "address": "Shantipath, Chanakyapuri",
        "landmark": "Near Embassy Area",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110067",
        "rating": 4.8,
        "reviewCount": 196,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:50:25.324671+00:00",
            "freshnessScore": 64.0,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-05",
        "name": "Statiq - Saket Select Citywalk Superhub",
        "operator": "Statiq",
        "lat": 28.5284,
        "lng": 77.2195,
        "address": "A-3, District Centre, Saket",
        "landmark": "Basement Parking B1",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110044",
        "rating": 4.6,
        "reviewCount": 226,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 120.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 3,
            "lastReportedAt": "2026-08-16T07:12:25.324671+00:00",
            "freshnessScore": 81.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-06",
        "name": "ChargeZone - Saket DLF South Court Plaza",
        "operator": "ChargeZone",
        "lat": 28.527,
        "lng": 77.218,
        "address": "Saket District Centre, Pushp Vihar",
        "landmark": "Opposite Select Citywalk",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110090",
        "rating": 4.8,
        "reviewCount": 203,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:56:25.324671+00:00",
            "freshnessScore": 68.8,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-07",
        "name": "Ather Grid - Hauz Khas Village Fast Charge",
        "operator": "Ather Grid",
        "lat": 28.5494,
        "lng": 77.2001,
        "address": "Hauz Khas Tank Rd, Deer Park",
        "landmark": "Near Hauz Khas Social",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110061",
        "rating": 4.8,
        "reviewCount": 200,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Ather Grid",
                "powerKw": 3.3,
                "totalCount": 4,
                "availableCount": 3,
                "pricePerKwh": 0.0,
                "pricePerMin": 1.0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:16:25.324671+00:00",
            "freshnessScore": 84.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-08",
        "name": "Tata Power - Vasant Kunj DLF Promenade Mall",
        "operator": "Tata Power",
        "lat": 28.5422,
        "lng": 77.1555,
        "address": "Nelson Mandela Marg, Vasant Kunj",
        "landmark": "Multi-Level Parking P2",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110057",
        "rating": 4.6,
        "reviewCount": 67,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:32:25.324671+00:00",
            "freshnessScore": 97.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-09",
        "name": "Statiq - Vasant Kunj Ambience Mall Hub",
        "operator": "Statiq",
        "lat": 28.541,
        "lng": 77.153,
        "address": "Nelson Mandela Marg, Ambience Mall",
        "landmark": "Basement Level 2",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110039",
        "rating": 4.9,
        "reviewCount": 178,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:18:25.324671+00:00",
            "freshnessScore": 86.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-10",
        "name": "ChargeZone - Aerocity Worldmark 1 Superhub",
        "operator": "ChargeZone",
        "lat": 28.5512,
        "lng": 77.1215,
        "address": "Asset Area 8, Hospitality District, Aerocity",
        "landmark": "Basement Parking B1",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110034",
        "rating": 4.5,
        "reviewCount": 130,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 120.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 1,
            "lastReportedAt": "2026-08-16T07:04:25.324671+00:00",
            "freshnessScore": 75.2,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-11",
        "name": "Tata Power - Aerocity Worldmark 3 Fast Hub",
        "operator": "Tata Power",
        "lat": 28.5525,
        "lng": 77.1235,
        "address": "Worldmark 3, Northern Access Rd, Aerocity",
        "landmark": "Near Aerocity Metro Station",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110089",
        "rating": 4.8,
        "reviewCount": 227,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:21:25.324671+00:00",
            "freshnessScore": 88.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-12",
        "name": "Tata Power - IGI Airport Terminal 3 Superhub",
        "operator": "Tata Power",
        "lat": 28.5562,
        "lng": 77.0855,
        "address": "Multi-Level Car Parking, Terminal 3, IGI Airport",
        "landmark": "P3 Level 1 Fast EV Bay",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110023",
        "rating": 4.7,
        "reviewCount": 151,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 150.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:21:25.324671+00:00",
            "freshnessScore": 88.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-13",
        "name": "Statiq - IGI Airport Terminal 1 Fast Bay",
        "operator": "Statiq",
        "lat": 28.5665,
        "lng": 77.112,
        "address": "Arrival Forecourt, Terminal 1D, IGI Airport",
        "landmark": "Near Terminal 1 Metro",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110076",
        "rating": 4.9,
        "reviewCount": 114,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 3,
            "lastReportedAt": "2026-08-16T07:08:25.324671+00:00",
            "freshnessScore": 78.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-14",
        "name": "Statiq - DLF Cyber City Building 10 Superhub",
        "operator": "Statiq",
        "lat": 28.495,
        "lng": 77.0895,
        "address": "DLF Phase 2, Cyber City, Gurugram",
        "landmark": "Building 10 Parking Plaza",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110088",
        "rating": 4.7,
        "reviewCount": 140,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 120.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:52:25.324671+00:00",
            "freshnessScore": 65.6,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-15",
        "name": "Tata Power - DLF Cyber Hub Phase 2 Fast Bay",
        "operator": "Tata Power",
        "lat": 28.4965,
        "lng": 77.087,
        "address": "DLF Cyber Hub, NH48, Gurugram",
        "landmark": "Cyber Hub Multi-Level Parking",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110065",
        "rating": 4.6,
        "reviewCount": 182,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:00:25.324671+00:00",
            "freshnessScore": 72.0,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-16",
        "name": "ChargeZone - DLF Horizon Center Golf Course Rd",
        "operator": "ChargeZone",
        "lat": 28.475,
        "lng": 77.098,
        "address": "One Horizon Center, Golf Course Rd, Gurugram",
        "landmark": "Basement 2 Executive EV Bay",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110038",
        "rating": 4.6,
        "reviewCount": 153,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:29:25.324671+00:00",
            "freshnessScore": 95.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-17",
        "name": "Statiq - Golf Course Ext Rd M3M Urbana",
        "operator": "Statiq",
        "lat": 28.405,
        "lng": 77.072,
        "address": "M3M Urbana, Sector 67, Gurugram",
        "landmark": "Ground Level EV Zone",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110080",
        "rating": 4.8,
        "reviewCount": 109,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:52:25.324671+00:00",
            "freshnessScore": 65.6,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-18",
        "name": "Tata Power - Sector 29 Leisure Valley Gurugram",
        "operator": "Tata Power",
        "lat": 28.468,
        "lng": 77.065,
        "address": "Leisure Valley Park Parking, Sector 29",
        "landmark": "Near IFFCO Chowk Metro",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110064",
        "rating": 4.7,
        "reviewCount": 112,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:32:25.324671+00:00",
            "freshnessScore": 97.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-19",
        "name": "Jio-bp pulse - Sohna Road ILD Trade Centre",
        "operator": "Jio-bp pulse",
        "lat": 28.428,
        "lng": 77.038,
        "address": "ILD Trade Centre, Sector 47, Sohna Rd",
        "landmark": "Near Subhash Chowk",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110078",
        "rating": 4.8,
        "reviewCount": 233,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:57:25.324671+00:00",
            "freshnessScore": 69.6,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-20",
        "name": "Statiq - Ambience Mall Gurugram NH48",
        "operator": "Statiq",
        "lat": 28.504,
        "lng": 77.097,
        "address": "NH48, Ambience Island, Gurugram",
        "landmark": "P1 Fast Charging Bay",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110052",
        "rating": 4.4,
        "reviewCount": 159,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:50:25.324671+00:00",
            "freshnessScore": 64.0,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-21",
        "name": "Kazam - Sector 56 Huda Market Gurugram",
        "operator": "Kazam",
        "lat": 28.432,
        "lng": 77.108,
        "address": "Sector 56 Market, Golf Course Rd",
        "landmark": "Near Sector 56 Rapid Metro",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110021",
        "rating": 4.9,
        "reviewCount": 72,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 30.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 16.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:18:25.324671+00:00",
            "freshnessScore": 86.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-22",
        "name": "Tata Power - Noida Sector 18 DLF Mall of India",
        "operator": "Tata Power",
        "lat": 28.5678,
        "lng": 77.3211,
        "address": "Plot M-03, Sector 18, Noida",
        "landmark": "Basement 3 Fast Charging Bay",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110093",
        "rating": 4.9,
        "reviewCount": 238,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:22:25.324671+00:00",
            "freshnessScore": 89.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-23",
        "name": "Statiq - Noida Sector 18 Atta Market Hub",
        "operator": "Statiq",
        "lat": 28.571,
        "lng": 77.323,
        "address": "Sector 18 Metro Parking, Noida",
        "landmark": "Near Wave Silver Tower",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110012",
        "rating": 4.9,
        "reviewCount": 75,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:14:25.324671+00:00",
            "freshnessScore": 83.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-24",
        "name": "Tata Power - Noida Sector 62 Electronic City Hub",
        "operator": "Tata Power",
        "lat": 28.628,
        "lng": 77.365,
        "address": "Stellar IT Park, Sector 62, Noida",
        "landmark": "Near Electronic City Metro",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110045",
        "rating": 4.5,
        "reviewCount": 171,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:32:25.324671+00:00",
            "freshnessScore": 97.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-25",
        "name": "ChargeZone - Noida Sector 62 C-Block Fast Charge",
        "operator": "ChargeZone",
        "lat": 28.622,
        "lng": 77.361,
        "address": "C-Block Commercial Complex, Sector 62",
        "landmark": "Near Fortis Hospital Noida",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110096",
        "rating": 4.7,
        "reviewCount": 155,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:52:25.324671+00:00",
            "freshnessScore": 65.6,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-26",
        "name": "Jio-bp pulse - Noida Sector 128 Jaypee Wish Town",
        "operator": "Jio-bp pulse",
        "lat": 28.521,
        "lng": 77.378,
        "address": "Jaypee Greens Wish Town, Sector 128, Noida",
        "landmark": "Near Jaypee Hospital",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110091",
        "rating": 4.6,
        "reviewCount": 225,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:54:25.324671+00:00",
            "freshnessScore": 67.19999999999999,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-27",
        "name": "Statiq - Noida Sector 137 Advant Navis Park",
        "operator": "Statiq",
        "lat": 28.502,
        "lng": 77.408,
        "address": "Advant Navis Business Park, Sector 137, Noida",
        "landmark": "Basement Parking Tower A",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110079",
        "rating": 4.7,
        "reviewCount": 206,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:29:25.324671+00:00",
            "freshnessScore": 95.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-28",
        "name": "Tata Power - Greater Noida Pari Chowk Hub",
        "operator": "Tata Power",
        "lat": 28.465,
        "lng": 77.508,
        "address": "Commercial Belt, Pari Chowk, Greater Noida",
        "landmark": "Near Pari Chowk Metro",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110085",
        "rating": 4.5,
        "reviewCount": 45,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:13:25.324671+00:00",
            "freshnessScore": 82.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-29",
        "name": "ChargeZone - Greater Noida India Expo Mart",
        "operator": "ChargeZone",
        "lat": 28.458,
        "lng": 77.498,
        "address": "Plot 23-25, Knowledge Park II, Greater Noida",
        "landmark": "Expo Mart Gate 1",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110062",
        "rating": 4.4,
        "reviewCount": 173,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:25:25.324671+00:00",
            "freshnessScore": 92.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-30",
        "name": "Statiq - Dwarka Sector 21 Metro Superhub",
        "operator": "Statiq",
        "lat": 28.5522,
        "lng": 77.0588,
        "address": "DMRC Multi-Level Parking, Sector 21 Dwarka",
        "landmark": "Platform Level Ground Lot",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110087",
        "rating": 4.8,
        "reviewCount": 111,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 120.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:14:25.324671+00:00",
            "freshnessScore": 83.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-31",
        "name": "Tata Power - Dwarka Sector 10 Vegas Mall Hub",
        "operator": "Tata Power",
        "lat": 28.585,
        "lng": 77.055,
        "address": "Vegas Mall, Sector 14 Dwarka",
        "landmark": "Lower Ground Fast Bay",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110050",
        "rating": 4.7,
        "reviewCount": 227,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:59:25.324671+00:00",
            "freshnessScore": 71.2,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-32",
        "name": "Tata Power - Janakpuri District Centre Hub",
        "operator": "Tata Power",
        "lat": 28.6285,
        "lng": 77.0788,
        "address": "Janak Cinema Complex, District Centre",
        "landmark": "Near Janakpuri West Metro",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110071",
        "rating": 4.8,
        "reviewCount": 89,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:25:25.324671+00:00",
            "freshnessScore": 92.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-33",
        "name": "Statiq - Rajouri Garden Pacific Mall Hub",
        "operator": "Statiq",
        "lat": 28.6433,
        "lng": 77.112,
        "address": "Tagore Garden, Najafgarh Rd, Rajouri Garden",
        "landmark": "Pacific Mall P2 Bay",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110028",
        "rating": 4.6,
        "reviewCount": 211,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 1,
            "lastReportedAt": "2026-08-16T07:16:25.324671+00:00",
            "freshnessScore": 84.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-34",
        "name": "Tata Power - Netaji Subhash Place Pitampura",
        "operator": "Tata Power",
        "lat": 28.6922,
        "lng": 77.1511,
        "address": "D-Mall, Netaji Subhash Place, Pitampura",
        "landmark": "NSP Metro Station Ground",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110017",
        "rating": 4.8,
        "reviewCount": 28,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:56:25.324671+00:00",
            "freshnessScore": 68.8,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-35",
        "name": "ChargeZone - Rohini Sector 10 Unity One Mall",
        "operator": "ChargeZone",
        "lat": 28.718,
        "lng": 77.115,
        "address": "Unity One Mall, Sector 10 Rohini",
        "landmark": "Near Rohini West Metro",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110073",
        "rating": 4.6,
        "reviewCount": 205,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 1,
            "lastReportedAt": "2026-08-16T07:05:25.324671+00:00",
            "freshnessScore": 76.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-36",
        "name": "Tata Power - Civil Lines Metro North Delhi",
        "operator": "Tata Power",
        "lat": 28.675,
        "lng": 77.225,
        "address": "Rajpur Road, Civil Lines",
        "landmark": "Near Delhi Vidhan Sabha",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110018",
        "rating": 4.5,
        "reviewCount": 107,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:31:25.324671+00:00",
            "freshnessScore": 96.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-37",
        "name": "Ather Grid - Lajpat Nagar Central Market",
        "operator": "Ather Grid",
        "lat": 28.57,
        "lng": 77.24,
        "address": "Central Market, Lajpat Nagar 2",
        "landmark": "Near Metro Gate 2",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110026",
        "rating": 4.6,
        "reviewCount": 68,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Ather Grid",
                "powerKw": 3.3,
                "totalCount": 4,
                "availableCount": 3,
                "pricePerKwh": 0.0,
                "pricePerMin": 1.0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:58:25.324671+00:00",
            "freshnessScore": 70.4,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-38",
        "name": "Tata Power - Nehru Place International Trade Tower",
        "operator": "Tata Power",
        "lat": 28.549,
        "lng": 77.252,
        "address": "International Trade Tower, Nehru Place",
        "landmark": "Near Nehru Place Bus Terminal",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110085",
        "rating": 4.9,
        "reviewCount": 72,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:50:25.324671+00:00",
            "freshnessScore": 64.0,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-39",
        "name": "Kazam - Kalkaji DDA Market EV Stop",
        "operator": "Kazam",
        "lat": 28.538,
        "lng": 77.26,
        "address": "Kalkaji Main Market, B-Block",
        "landmark": "Near Deshbandhu College",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110075",
        "rating": 4.5,
        "reviewCount": 126,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 30.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 16.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:24:25.324671+00:00",
            "freshnessScore": 91.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-40",
        "name": "Zeon Charging - Okhla Phase 3 Industrial Hub",
        "operator": "Zeon Charging",
        "lat": 28.532,
        "lng": 77.275,
        "address": "Modi Mill Compound, Okhla Phase 3",
        "landmark": "Near NSIC Metro Station",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110077",
        "rating": 4.6,
        "reviewCount": 47,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:53:25.324671+00:00",
            "freshnessScore": 66.4,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-41",
        "name": "Tata Power - Mayur Vihar Phase 1 Star City Mall",
        "operator": "Tata Power",
        "lat": 28.605,
        "lng": 77.295,
        "address": "Mayur Vihar Phase 1 District Centre",
        "landmark": "Star City Mall Ground Lot",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110099",
        "rating": 4.8,
        "reviewCount": 177,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 2,
            "lastReportedAt": "2026-08-16T06:59:25.324671+00:00",
            "freshnessScore": 71.2,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-42",
        "name": "Statiq - Faridabad Sector 15 Crown Plaza",
        "operator": "Statiq",
        "lat": 28.405,
        "lng": 77.318,
        "address": "Mathura Road, Sector 15 Faridabad",
        "landmark": "Crown Plaza Mall Ground",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110069",
        "rating": 4.4,
        "reviewCount": 37,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:28:25.324671+00:00",
            "freshnessScore": 94.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-43",
        "name": "Tata Power - Faridabad Badarpur Border Hub",
        "operator": "Tata Power",
        "lat": 28.495,
        "lng": 77.302,
        "address": "Mathura Road, Sarai Metro, Faridabad",
        "landmark": "Near Toll Plaza",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110053",
        "rating": 4.5,
        "reviewCount": 102,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:32:25.324671+00:00",
            "freshnessScore": 97.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-44",
        "name": "Statiq - Ghaziabad Indirapuram Habitat Centre",
        "operator": "Statiq",
        "lat": 28.642,
        "lng": 77.375,
        "address": "Ahinsa Khand 1, Indirapuram, Ghaziabad",
        "landmark": "Indirapuram Habitat Parking",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110035",
        "rating": 4.6,
        "reviewCount": 100,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:22:25.324671+00:00",
            "freshnessScore": 89.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-del-45",
        "name": "Zeon Charging - Manesar IMT Fast Superhub",
        "operator": "Zeon Charging",
        "lat": 28.365,
        "lng": 76.925,
        "address": "Sector 8, IMT Manesar, Gurugram",
        "landmark": "Near Maruti Suzuki Plant",
        "city": "Delhi NCR",
        "state": "Delhi",
        "pincode": "110045",
        "rating": 4.9,
        "reviewCount": 193,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 120.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:31:25.324671+00:00",
            "freshnessScore": 96.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-01",
        "name": "Tata Power - BKC Maker Maxity Superhub",
        "operator": "Tata Power",
        "lat": 19.0625,
        "lng": 72.864,
        "address": "Maker Maxity, Bandra Kurla Complex, Bandra East",
        "landmark": "BKC Entry, Bandra Kurla Complex",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400092",
        "rating": 4.4,
        "reviewCount": 136,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 150.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:50:25.324671+00:00",
            "freshnessScore": 64.0,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-02",
        "name": "ChargeZone - BKC Jio World Drive Fast Hub",
        "operator": "ChargeZone",
        "lat": 19.0665,
        "lng": 72.8685,
        "address": "Jio World Drive, Maker Maxity, BKC",
        "landmark": "Level B2 Luxury EV Bay",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400074",
        "rating": 4.5,
        "reviewCount": 57,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:00:25.324671+00:00",
            "freshnessScore": 72.0,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-03",
        "name": "Statiq - BKC Godrej One Business Hub",
        "operator": "Statiq",
        "lat": 19.06,
        "lng": 72.859,
        "address": "G-Block, Bandra Kurla Complex",
        "landmark": "Godrej One East Wing",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400055",
        "rating": 4.8,
        "reviewCount": 133,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:11:25.324671+00:00",
            "freshnessScore": 80.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-04",
        "name": "Tata Power - Nariman Point Maker Chambers",
        "operator": "Tata Power",
        "lat": 18.928,
        "lng": 72.823,
        "address": "Jamnalal Bajaj Marg, Nariman Point",
        "landmark": "Maker Chambers V Parking",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400099",
        "rating": 4.8,
        "reviewCount": 64,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:04:25.324671+00:00",
            "freshnessScore": 75.2,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-05",
        "name": "Tata Power - Marine Drive Trident Fast Bay",
        "operator": "Tata Power",
        "lat": 18.932,
        "lng": 72.822,
        "address": "Netaji Subhash Chandra Bose Rd, Marine Drive",
        "landmark": "Trident Hotel Ground Lot",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400025",
        "rating": 4.6,
        "reviewCount": 181,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:24:25.324671+00:00",
            "freshnessScore": 91.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-06",
        "name": "Statiq - Colaba Causeway Regal Cinema Hub",
        "operator": "Statiq",
        "lat": 18.922,
        "lng": 72.831,
        "address": "Shahid Bhagat Singh Rd, Colaba",
        "landmark": "Near Regal Cinema Circle",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400061",
        "rating": 4.7,
        "reviewCount": 179,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 1,
            "lastReportedAt": "2026-08-16T06:53:25.324671+00:00",
            "freshnessScore": 66.4,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-07",
        "name": "Tata Power - Lower Parel Phoenix Palladium Mall",
        "operator": "Tata Power",
        "lat": 18.995,
        "lng": 72.825,
        "address": "462 Senapati Bapat Marg, Lower Parel",
        "landmark": "Multi-Level Car Parking P3",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400031",
        "rating": 4.7,
        "reviewCount": 140,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:01:25.324671+00:00",
            "freshnessScore": 72.8,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-08",
        "name": "ChargeZone - Lower Parel One World Center",
        "operator": "ChargeZone",
        "lat": 18.998,
        "lng": 72.831,
        "address": "Senapati Bapat Marg, Lower Parel West",
        "landmark": "Tower 2 Executive Parking",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400044",
        "rating": 4.4,
        "reviewCount": 70,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 1,
            "lastReportedAt": "2026-08-16T07:18:25.324671+00:00",
            "freshnessScore": 86.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-09",
        "name": "Jio-bp pulse - Worli Atria Mall Hub",
        "operator": "Jio-bp pulse",
        "lat": 19.004,
        "lng": 72.818,
        "address": "Dr Annie Besant Rd, Worli",
        "landmark": "Atria Mall P1 Bay",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400046",
        "rating": 4.8,
        "reviewCount": 111,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:29:25.324671+00:00",
            "freshnessScore": 95.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-10",
        "name": "Ather Grid - Worli Seaface Promenade Stop",
        "operator": "Ather Grid",
        "lat": 19.015,
        "lng": 72.815,
        "address": "Worli Seaface North Promenade",
        "landmark": "Near Sea Link Entry",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400065",
        "rating": 4.5,
        "reviewCount": 51,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Ather Grid",
                "powerKw": 3.3,
                "totalCount": 4,
                "availableCount": 2,
                "pricePerKwh": 0.0,
                "pricePerMin": 1.0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:58:25.324671+00:00",
            "freshnessScore": 70.4,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-11",
        "name": "Tata Power - Prabhadevi Siddhivinayak Plaza",
        "operator": "Tata Power",
        "lat": 19.017,
        "lng": 72.831,
        "address": "SK Bole Rd, Prabhadevi",
        "landmark": "Near Siddhivinayak Temple Gate",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400078",
        "rating": 4.8,
        "reviewCount": 76,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:10:25.324671+00:00",
            "freshnessScore": 80.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-12",
        "name": "Tata Power - Dadar Shivaji Park Fast Hub",
        "operator": "Tata Power",
        "lat": 19.028,
        "lng": 72.839,
        "address": "Cadell Road, Shivaji Park, Dadar West",
        "landmark": "Near Chaityabhoomi",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400055",
        "rating": 4.8,
        "reviewCount": 159,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 3,
            "lastReportedAt": "2026-08-16T07:05:25.324671+00:00",
            "freshnessScore": 76.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-13",
        "name": "Statiq - Bandra West Linking Road Hub",
        "operator": "Statiq",
        "lat": 19.06,
        "lng": 72.835,
        "address": "Linking Road, Bandra West",
        "landmark": "Near National College",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400097",
        "rating": 4.6,
        "reviewCount": 66,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:30:25.324671+00:00",
            "freshnessScore": 96.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-14",
        "name": "Ather Grid - Bandra West Bandstand Promenade",
        "operator": "Ather Grid",
        "lat": 19.045,
        "lng": 72.82,
        "address": "BJ Road, Bandstand, Bandra West",
        "landmark": "Near Mannat / Bandra Fort",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400013",
        "rating": 4.5,
        "reviewCount": 194,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Ather Grid",
                "powerKw": 3.3,
                "totalCount": 4,
                "availableCount": 3,
                "pricePerKwh": 0.0,
                "pricePerMin": 1.0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:11:25.324671+00:00",
            "freshnessScore": 80.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-15",
        "name": "Kazam - Khar Linking Road Corner",
        "operator": "Kazam",
        "lat": 19.07,
        "lng": 72.836,
        "address": "14th Road Corner, Linking Rd, Khar West",
        "landmark": "Near Khar Police Station",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400056",
        "rating": 4.5,
        "reviewCount": 174,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 30.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 16.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:02:25.324671+00:00",
            "freshnessScore": 73.6,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-16",
        "name": "Tata Power - Juhu Tara Road JW Marriott Hub",
        "operator": "Tata Power",
        "lat": 19.098,
        "lng": 72.826,
        "address": "Juhu Tara Road, Juhu Beach",
        "landmark": "Opposite JW Marriott",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400021",
        "rating": 4.9,
        "reviewCount": 50,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:07:25.324671+00:00",
            "freshnessScore": 77.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-17",
        "name": "Tata Power - Andheri East MIDC Marol Hub",
        "operator": "Tata Power",
        "lat": 19.118,
        "lng": 72.875,
        "address": "Central Road, MIDC Industrial Area, Andheri East",
        "landmark": "Near Marol Metro Station",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400091",
        "rating": 4.7,
        "reviewCount": 217,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:56:25.324671+00:00",
            "freshnessScore": 68.8,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-18",
        "name": "ChargeZone - Andheri East SEEPZ Tech Gate",
        "operator": "ChargeZone",
        "lat": 19.125,
        "lng": 72.882,
        "address": "Gate 1, SEEPZ Complex, Andheri East",
        "landmark": "Commercial Plaza Ground",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400047",
        "rating": 4.4,
        "reviewCount": 124,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:12:25.324671+00:00",
            "freshnessScore": 81.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-19",
        "name": "Statiq - Andheri West Infinity Mall Hub",
        "operator": "Statiq",
        "lat": 19.141,
        "lng": 72.831,
        "address": "Link Road, Oshiwara, Andheri West",
        "landmark": "Infinity Mall Basement 1",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400018",
        "rating": 4.9,
        "reviewCount": 172,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:17:25.324671+00:00",
            "freshnessScore": 85.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-20",
        "name": "Ather Grid - Andheri West Lokhandwala Hub",
        "operator": "Ather Grid",
        "lat": 19.145,
        "lng": 72.825,
        "address": "Lokhandwala Complex Main Market",
        "landmark": "Near Celebrations Club",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400034",
        "rating": 4.7,
        "reviewCount": 186,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Ather Grid",
                "powerKw": 3.3,
                "totalCount": 4,
                "availableCount": 2,
                "pricePerKwh": 0.0,
                "pricePerMin": 1.0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:17:25.324671+00:00",
            "freshnessScore": 85.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-21",
        "name": "Tata Power - Goregaon Nesco Exhibition Centre",
        "operator": "Tata Power",
        "lat": 19.155,
        "lng": 72.855,
        "address": "Western Express Highway, Goregaon East",
        "landmark": "Nesco Centre Hall 1 Parking",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400085",
        "rating": 4.4,
        "reviewCount": 28,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:26:25.324671+00:00",
            "freshnessScore": 92.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-22",
        "name": "Statiq - Goregaon Oberoi Mall Superhub",
        "operator": "Statiq",
        "lat": 19.174,
        "lng": 72.862,
        "address": "Oberoi Garden City, Western Express Highway",
        "landmark": "Basement Parking B2",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400066",
        "rating": 4.8,
        "reviewCount": 227,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 120.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:07:25.324671+00:00",
            "freshnessScore": 77.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-23",
        "name": "Tata Power - Malad Inorbit Mall Fast Bay",
        "operator": "Tata Power",
        "lat": 19.182,
        "lng": 72.835,
        "address": "Link Road, Malad West",
        "landmark": "Inorbit Mall Open Fast Bay",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400019",
        "rating": 4.4,
        "reviewCount": 76,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:01:25.324671+00:00",
            "freshnessScore": 72.8,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-24",
        "name": "ChargeZone - Kandivali Growel's 101 Mall",
        "operator": "ChargeZone",
        "lat": 19.205,
        "lng": 72.852,
        "address": "Akurli Road, Kandivali East",
        "landmark": "Growel's 101 Ground Lot",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400092",
        "rating": 4.7,
        "reviewCount": 38,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:51:25.324671+00:00",
            "freshnessScore": 64.8,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-25",
        "name": "Kazam - Borivali West Shimpoli Corner",
        "operator": "Kazam",
        "lat": 19.231,
        "lng": 72.848,
        "address": "Shimpoli Road, Borivali West",
        "landmark": "Near Borivali Station West",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400021",
        "rating": 4.7,
        "reviewCount": 132,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 30.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 16.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:54:25.324671+00:00",
            "freshnessScore": 67.19999999999999,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-26",
        "name": "Tata Power - Mumbai Airport T2 International Hub",
        "operator": "Tata Power",
        "lat": 19.0965,
        "lng": 72.8745,
        "address": "Chhatrapati Shivaji Maharaj Intl Airport, Sahar",
        "landmark": "MLCP P6 Fast Charging Lounge",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400036",
        "rating": 4.7,
        "reviewCount": 51,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:12:25.324671+00:00",
            "freshnessScore": 81.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-27",
        "name": "Statiq - Mumbai Airport T1 Domestic Hub",
        "operator": "Statiq",
        "lat": 19.0885,
        "lng": 72.854,
        "address": "Terminal 1B Arrival, Santacruz East",
        "landmark": "Ground Level Cab Lounge",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400032",
        "rating": 4.7,
        "reviewCount": 25,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:11:25.324671+00:00",
            "freshnessScore": 80.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-28",
        "name": "Statiq - Kurla Phoenix Marketcity Hub",
        "operator": "Statiq",
        "lat": 19.086,
        "lng": 72.889,
        "address": "LBS Marg, Kurla West",
        "landmark": "Phoenix Marketcity P3 Bay",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400070",
        "rating": 4.9,
        "reviewCount": 57,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:53:25.324671+00:00",
            "freshnessScore": 66.4,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-29",
        "name": "Tata Power - Chembur Diamond Garden Fast Bay",
        "operator": "Tata Power",
        "lat": 19.052,
        "lng": 72.899,
        "address": "Central Avenue Road, Chembur",
        "landmark": "Near Diamond Garden Circle",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400095",
        "rating": 4.6,
        "reviewCount": 80,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:13:25.324671+00:00",
            "freshnessScore": 82.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-30",
        "name": "Tata Power - Ghatkopar R City Mall Superhub",
        "operator": "Tata Power",
        "lat": 19.098,
        "lng": 72.915,
        "address": "LBS Marg, Amrut Nagar, Ghatkopar West",
        "landmark": "North Wing Multi-Level Parking",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400041",
        "rating": 4.7,
        "reviewCount": 240,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 150.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:27:25.324671+00:00",
            "freshnessScore": 93.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-31",
        "name": "BESCOM - Sion Circle Highway Hub",
        "operator": "BESCOM",
        "lat": 19.04,
        "lng": 72.862,
        "address": "Dr Ambedkar Rd, Sion Circle",
        "landmark": "Near Sion Fort",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400076",
        "rating": 4.7,
        "reviewCount": 53,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 8.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:28:25.324671+00:00",
            "freshnessScore": 94.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-32",
        "name": "Tata Power - Vashi Inorbit Mall Navi Mumbai",
        "operator": "Tata Power",
        "lat": 19.065,
        "lng": 72.998,
        "address": "Sector 30A, Vashi, Navi Mumbai",
        "landmark": "Inorbit Mall Ground Bay",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400042",
        "rating": 4.4,
        "reviewCount": 182,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:50:25.324671+00:00",
            "freshnessScore": 64.0,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-33",
        "name": "Statiq - Vashi Sector 17 Commercial Hub",
        "operator": "Statiq",
        "lat": 19.074,
        "lng": 73.004,
        "address": "Sector 17, Vashi, Navi Mumbai",
        "landmark": "Near APMC Market",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400092",
        "rating": 4.6,
        "reviewCount": 94,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 1,
            "lastReportedAt": "2026-08-16T07:16:25.324671+00:00",
            "freshnessScore": 84.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-34",
        "name": "Jio-bp pulse - Nerul Palm Beach Road Hub",
        "operator": "Jio-bp pulse",
        "lat": 19.032,
        "lng": 73.018,
        "address": "Palm Beach Road, Nerul, Navi Mumbai",
        "landmark": "Near DY Patil Stadium",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400041",
        "rating": 4.4,
        "reviewCount": 153,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:18:25.324671+00:00",
            "freshnessScore": 86.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-35",
        "name": "ChargeZone - Belapur CBD Station Complex",
        "operator": "ChargeZone",
        "lat": 19.018,
        "lng": 73.038,
        "address": "Sector 11, CBD Belapur, Navi Mumbai",
        "landmark": "Near Belapur Railway Station",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400029",
        "rating": 4.8,
        "reviewCount": 184,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:55:25.324671+00:00",
            "freshnessScore": 68.0,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-36",
        "name": "Kazam - Kharghar Central Park Fast Stop",
        "operator": "Kazam",
        "lat": 19.045,
        "lng": 73.068,
        "address": "Sector 23, Kharghar, Navi Mumbai",
        "landmark": "Near Golf Course",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400067",
        "rating": 4.4,
        "reviewCount": 178,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 30.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 16.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:09:25.324671+00:00",
            "freshnessScore": 79.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-37",
        "name": "Tata Power - Thane Viviana Mall Superhub",
        "operator": "Tata Power",
        "lat": 19.208,
        "lng": 72.972,
        "address": "Eastern Express Highway, Thane West",
        "landmark": "Viviana Mall Basement 1",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400052",
        "rating": 4.4,
        "reviewCount": 129,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 150.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:30:25.324671+00:00",
            "freshnessScore": 96.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-38",
        "name": "Statiq - Thane Ghodbunder Road D-Mart",
        "operator": "Statiq",
        "lat": 19.265,
        "lng": 72.965,
        "address": "Ghodbunder Road, Kasarvadavali, Thane",
        "landmark": "D-Mart Fast Charging Lot",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400056",
        "rating": 4.7,
        "reviewCount": 42,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:19:25.324671+00:00",
            "freshnessScore": 87.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-39",
        "name": "ChargeZone - Thane Pokhran Road 2 Tech Hub",
        "operator": "ChargeZone",
        "lat": 19.215,
        "lng": 72.955,
        "address": "Pokhran Road 2, Gandhi Nagar, Thane",
        "landmark": "Near Glaxo Compound",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400031",
        "rating": 4.6,
        "reviewCount": 36,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:25:25.324671+00:00",
            "freshnessScore": 92.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-mum-40",
        "name": "Zeon Charging - Mira Road Western Highway Hub",
        "operator": "Zeon Charging",
        "lat": 19.285,
        "lng": 72.875,
        "address": "Western Express Highway, Mira Bhayandar",
        "landmark": "Near Kashimira Toll",
        "city": "Mumbai",
        "state": "Maharashtra",
        "pincode": "400081",
        "rating": 4.6,
        "reviewCount": 39,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:30:25.324671+00:00",
            "freshnessScore": 96.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hyd-01",
        "name": "Tata Power - Hitec City Cyber Towers Superhub",
        "operator": "Tata Power",
        "lat": 17.4504,
        "lng": 78.3808,
        "address": "Hitec City Main Rd, Madhapur",
        "landmark": "Opposite Cyber Gateway Gate 1",
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500013",
        "rating": 4.5,
        "reviewCount": 149,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 150.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 1,
            "lastReportedAt": "2026-08-16T06:57:25.324671+00:00",
            "freshnessScore": 69.6,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hyd-02",
        "name": "Statiq - Hitec City Raheja Mindspace Hub",
        "operator": "Statiq",
        "lat": 17.442,
        "lng": 78.375,
        "address": "Building 12, Mindspace SEZ, Madhapur",
        "landmark": "Mindspace Central Plaza",
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500031",
        "rating": 4.6,
        "reviewCount": 176,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:59:25.324671+00:00",
            "freshnessScore": 71.2,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hyd-03",
        "name": "ChargeZone - Knowledge City Salarpuria Sattva",
        "operator": "ChargeZone",
        "lat": 17.435,
        "lng": 78.382,
        "address": "Knowledge City, Silpa Gram Craft Village",
        "landmark": "Tower 2 Executive Parking",
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500045",
        "rating": 4.6,
        "reviewCount": 88,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:19:25.324671+00:00",
            "freshnessScore": 87.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hyd-04",
        "name": "Tata Power - Inorbit Mall Madhapur Superhub",
        "operator": "Tata Power",
        "lat": 17.434,
        "lng": 78.387,
        "address": "Inorbit Mall Rd, Mindspace, Madhapur",
        "landmark": "Basement Level 2",
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500047",
        "rating": 4.5,
        "reviewCount": 128,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 150.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:51:25.324671+00:00",
            "freshnessScore": 64.8,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hyd-05",
        "name": "Ather Grid - Durgam Cheruvu Cable Bridge Hub",
        "operator": "Ather Grid",
        "lat": 17.431,
        "lng": 78.394,
        "address": "Cable Bridge Road, Jubilee Hills Entry",
        "landmark": "Near Durgam Cheruvu Viewpoint",
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500055",
        "rating": 4.5,
        "reviewCount": 36,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Ather Grid",
                "powerKw": 3.3,
                "totalCount": 4,
                "availableCount": 3,
                "pricePerKwh": 0.0,
                "pricePerMin": 1.0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:50:25.324671+00:00",
            "freshnessScore": 64.0,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hyd-06",
        "name": "Kazam - Madhapur Metro Station Hub",
        "operator": "Kazam",
        "lat": 17.448,
        "lng": 78.391,
        "address": "Metro Pillar 1740, Madhapur Main Rd",
        "landmark": "Metro Station Ground Parking",
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500073",
        "rating": 4.7,
        "reviewCount": 235,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 30.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 16.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:27:25.324671+00:00",
            "freshnessScore": 93.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hyd-07",
        "name": "Tata Power - Gachibowli Stadium Junction Hub",
        "operator": "Tata Power",
        "lat": 17.445,
        "lng": 78.348,
        "address": "Old Mumbai Highway, Gachibowli",
        "landmark": "Near GMC Balayogi Stadium",
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500088",
        "rating": 4.9,
        "reviewCount": 176,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:08:25.324671+00:00",
            "freshnessScore": 78.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hyd-08",
        "name": "Statiq - DLF Cybercity Gachibowli Fast Bay",
        "operator": "Statiq",
        "lat": 17.448,
        "lng": 78.358,
        "address": "DLF Cybercity, APHB Colony, Gachibowli",
        "landmark": "DLF Food Court Ground Lot",
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500098",
        "rating": 4.8,
        "reviewCount": 143,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:12:25.324671+00:00",
            "freshnessScore": 81.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hyd-09",
        "name": "ChargeZone - WaveRock SEZ Nanakramguda",
        "operator": "ChargeZone",
        "lat": 17.418,
        "lng": 78.342,
        "address": "WaveRock, Financial District, Nanakramguda",
        "landmark": "Tower B Fast Charging Point",
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500087",
        "rating": 4.8,
        "reviewCount": 218,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:24:25.324671+00:00",
            "freshnessScore": 91.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hyd-10",
        "name": "Tata Power - Financial District One West Hub",
        "operator": "Tata Power",
        "lat": 17.415,
        "lng": 78.338,
        "address": "Financial District, Nanakramguda",
        "landmark": "One West Commercial Tower",
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500017",
        "rating": 4.8,
        "reviewCount": 126,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:12:25.324671+00:00",
            "freshnessScore": 81.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hyd-11",
        "name": "Jio-bp pulse - Kokapet Neopolis Tech Hub",
        "operator": "Jio-bp pulse",
        "lat": 17.408,
        "lng": 78.325,
        "address": "Neopolis Layout, Kokapet, Gandipet",
        "landmark": "Trumpet Road Junction",
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500078",
        "rating": 4.5,
        "reviewCount": 178,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:55:25.324671+00:00",
            "freshnessScore": 68.0,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hyd-12",
        "name": "Zeon Charging - ISB Road Financial District",
        "operator": "Zeon Charging",
        "lat": 17.425,
        "lng": 78.332,
        "address": "ISB Road, Gachibowli",
        "landmark": "Near Microsoft Campus",
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500077",
        "rating": 4.7,
        "reviewCount": 186,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:25:25.324671+00:00",
            "freshnessScore": 92.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hyd-13",
        "name": "Tata Power - Jubilee Hills Road No 36 Hub",
        "operator": "Tata Power",
        "lat": 17.432,
        "lng": 78.408,
        "address": "Road No 36, Jubilee Hills",
        "landmark": "Near Peddamma Temple Metro",
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500017",
        "rating": 4.4,
        "reviewCount": 121,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:01:25.324671+00:00",
            "freshnessScore": 72.8,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hyd-14",
        "name": "Ather Grid - Jubilee Hills Road No 10 Cafe Bay",
        "operator": "Ather Grid",
        "lat": 17.428,
        "lng": 78.418,
        "address": "Road No 10, Jubilee Hills",
        "landmark": "Near Concu Bakery",
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500087",
        "rating": 4.6,
        "reviewCount": 207,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Ather Grid",
                "powerKw": 3.3,
                "totalCount": 4,
                "availableCount": 2,
                "pricePerKwh": 0.0,
                "pricePerMin": 1.0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:07:25.324671+00:00",
            "freshnessScore": 77.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hyd-15",
        "name": "Statiq - Banjara Hills Road No 1 GVK One",
        "operator": "Statiq",
        "lat": 17.42,
        "lng": 78.448,
        "address": "GVK One Mall, Rd No 1, Banjara Hills",
        "landmark": "Lower Ground Fast Bay",
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500098",
        "rating": 4.4,
        "reviewCount": 27,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 3,
            "lastReportedAt": "2026-08-16T06:50:25.324671+00:00",
            "freshnessScore": 64.0,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hyd-16",
        "name": "Tata Power - Banjara Hills Road No 12 Hub",
        "operator": "Tata Power",
        "lat": 17.412,
        "lng": 78.435,
        "address": "Road No 12, Banjara Hills",
        "landmark": "Near Taj Krishna",
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500029",
        "rating": 4.7,
        "reviewCount": 77,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:11:25.324671+00:00",
            "freshnessScore": 80.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hyd-17",
        "name": "ChargeZone - Somajiguda The Park Hotel Bay",
        "operator": "ChargeZone",
        "lat": 17.425,
        "lng": 78.462,
        "address": "Raj Bhavan Road, Somajiguda",
        "landmark": "The Park Hotel Parking",
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500080",
        "rating": 4.4,
        "reviewCount": 229,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:56:25.324671+00:00",
            "freshnessScore": 68.8,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hyd-18",
        "name": "Tata Power - Begumpet Airport Old Terminal",
        "operator": "Tata Power",
        "lat": 17.448,
        "lng": 78.468,
        "address": "Begumpet Airport Road, Prakash Nagar",
        "landmark": "Old Airport VIP Lounge",
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500040",
        "rating": 4.8,
        "reviewCount": 185,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:50:25.324671+00:00",
            "freshnessScore": 64.0,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hyd-19",
        "name": "Statiq - Begumpet Lifestyle Building",
        "operator": "Statiq",
        "lat": 17.442,
        "lng": 78.455,
        "address": "Begumpet Main Road, Kundanbagh",
        "landmark": "Lifestyle Store Parking",
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500094",
        "rating": 4.5,
        "reviewCount": 36,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:22:25.324671+00:00",
            "freshnessScore": 89.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hyd-20",
        "name": "Tata Power - Punjagutta Hyderabad Central Mall",
        "operator": "Tata Power",
        "lat": 17.428,
        "lng": 78.452,
        "address": "Panjagutta Circle, Nagarjuna Hills",
        "landmark": "Central Mall P1 Bay",
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500035",
        "rating": 4.5,
        "reviewCount": 196,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 3,
            "lastReportedAt": "2026-08-16T06:55:25.324671+00:00",
            "freshnessScore": 68.0,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hyd-21",
        "name": "Tata Power - Secunderabad Paradise Circle",
        "operator": "Tata Power",
        "lat": 17.442,
        "lng": 78.488,
        "address": "MG Road, Paradise Circle, Secunderabad",
        "landmark": "Near Paradise Biryani",
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500041",
        "rating": 4.5,
        "reviewCount": 170,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:26:25.324671+00:00",
            "freshnessScore": 92.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hyd-22",
        "name": "BESCOM - Secunderabad Clock Tower Hub",
        "operator": "BESCOM",
        "lat": 17.44,
        "lng": 78.501,
        "address": "Sarojini Devi Rd, Secunderabad",
        "landmark": "Near Clock Tower Grounds",
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500029",
        "rating": 4.7,
        "reviewCount": 91,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 8.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:18:25.324671+00:00",
            "freshnessScore": 86.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hyd-23",
        "name": "Jio-bp pulse - Kompally Cineplanet Fast Hub",
        "operator": "Jio-bp pulse",
        "lat": 17.535,
        "lng": 78.488,
        "address": "Medchal Highway NH44, Kompally",
        "landmark": "Cineplanet Multiplex Lot",
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500059",
        "rating": 4.7,
        "reviewCount": 145,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:33:25.324671+00:00",
            "freshnessScore": 98.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hyd-24",
        "name": "Tata Power - Uppal Metro Station Superhub",
        "operator": "Tata Power",
        "lat": 17.398,
        "lng": 78.558,
        "address": "Inner Ring Road, Uppal",
        "landmark": "Metro Multi-Level Parking",
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500081",
        "rating": 4.7,
        "reviewCount": 55,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 150.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:01:25.324671+00:00",
            "freshnessScore": 72.8,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hyd-25",
        "name": "Statiq - LB Nagar Ring Road Fast Bay",
        "operator": "Statiq",
        "lat": 17.352,
        "lng": 78.551,
        "address": "Vijayawada Highway NH65, LB Nagar",
        "landmark": "LB Nagar Junction Circle",
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500013",
        "rating": 4.6,
        "reviewCount": 52,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:19:25.324671+00:00",
            "freshnessScore": 87.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hyd-26",
        "name": "Kazam - Kothapet Victoria Memorial Hub",
        "operator": "Kazam",
        "lat": 17.368,
        "lng": 78.541,
        "address": "National Highway 65, Kothapet",
        "landmark": "Near Metro Station",
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500096",
        "rating": 4.9,
        "reviewCount": 55,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 30.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 16.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:03:25.324671+00:00",
            "freshnessScore": 74.4,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hyd-27",
        "name": "Statiq - Kukatpally Forum Sujana Mall",
        "operator": "Statiq",
        "lat": 17.485,
        "lng": 78.388,
        "address": "Nexus Hyderabad Mall, KPHB Colony",
        "landmark": "Basement Parking B2",
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500059",
        "rating": 4.5,
        "reviewCount": 54,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:10:25.324671+00:00",
            "freshnessScore": 80.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hyd-28",
        "name": "Tata Power - Kukatpally KPHB Colony Hub",
        "operator": "Tata Power",
        "lat": 17.492,
        "lng": 78.398,
        "address": "Road No 1, KPHB Colony, Kukatpally",
        "landmark": "Near JNTU Metro Station",
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500082",
        "rating": 4.4,
        "reviewCount": 62,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:54:25.324671+00:00",
            "freshnessScore": 67.19999999999999,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hyd-29",
        "name": "Ather Grid - Kondapur Botanical Garden Hub",
        "operator": "Ather Grid",
        "lat": 17.458,
        "lng": 78.362,
        "address": "Gachibowli - Miyapur Rd, Kondapur",
        "landmark": "Opposite Botanical Garden",
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500090",
        "rating": 4.8,
        "reviewCount": 156,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Ather Grid",
                "powerKw": 3.3,
                "totalCount": 4,
                "availableCount": 2,
                "pricePerKwh": 0.0,
                "pricePerMin": 1.0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:14:25.324671+00:00",
            "freshnessScore": 83.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hyd-30",
        "name": "Tata Power - Miyapur Metro Terminal Superhub",
        "operator": "Tata Power",
        "lat": 17.498,
        "lng": 78.358,
        "address": "Miyapur Metro Station Terminal, NH65",
        "landmark": "North Terminal EV Bay",
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500052",
        "rating": 4.6,
        "reviewCount": 231,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 150.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:18:25.324671+00:00",
            "freshnessScore": 86.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hyd-31",
        "name": "ChargeZone - Manikonda Lanco Hills Hub",
        "operator": "ChargeZone",
        "lat": 17.412,
        "lng": 78.375,
        "address": "Lanco Hills Road, Manikonda",
        "landmark": "Lanco Hills Mega Mall Lot",
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500097",
        "rating": 4.9,
        "reviewCount": 149,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:58:25.324671+00:00",
            "freshnessScore": 70.4,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hyd-32",
        "name": "Tata Power - RGIA Shamshabad Airport MLCP",
        "operator": "Tata Power",
        "lat": 17.2405,
        "lng": 78.4295,
        "address": "Rajiv Gandhi Intl Airport, Shamshabad",
        "landmark": "Multi-Level Car Parking Level 1",
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500099",
        "rating": 4.8,
        "reviewCount": 47,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:14:25.324671+00:00",
            "freshnessScore": 83.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hyd-33",
        "name": "Statiq - RGIA Airport Cargo Roundabout",
        "operator": "Statiq",
        "lat": 17.245,
        "lng": 78.435,
        "address": "Airport Approach Rd, Shamshabad",
        "landmark": "Cargo Village Entry Bay",
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500070",
        "rating": 4.9,
        "reviewCount": 164,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:27:25.324671+00:00",
            "freshnessScore": 93.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hyd-34",
        "name": "BESCOM - Nampally Exhibition Grounds Hub",
        "operator": "BESCOM",
        "lat": 17.39,
        "lng": 78.472,
        "address": "Mukarram Jahi Rd, Nampally",
        "landmark": "Near Nampally Railway Station",
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500072",
        "rating": 4.5,
        "reviewCount": 86,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 8.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 3,
            "lastReportedAt": "2026-08-16T07:32:25.324671+00:00",
            "freshnessScore": 97.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hyd-35",
        "name": "Kazam - Charminar Nayapul EV Fast Stop",
        "operator": "Kazam",
        "lat": 17.368,
        "lng": 78.475,
        "address": "High Court Road, Nayapul",
        "landmark": "Near Salar Jung Museum",
        "city": "Hyderabad",
        "state": "Telangana",
        "pincode": "500030",
        "rating": 4.5,
        "reviewCount": 94,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 30.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 16.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:10:25.324671+00:00",
            "freshnessScore": 80.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-pun-01",
        "name": "Tata Power - Koregaon Park North Main Rd",
        "operator": "Tata Power",
        "lat": 18.5362,
        "lng": 73.894,
        "address": "North Main Road, Koregaon Park",
        "landmark": "Near Lane 7 Junction",
        "city": "Pune",
        "state": "Maharashtra",
        "pincode": "411059",
        "rating": 4.5,
        "reviewCount": 42,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:19:25.324671+00:00",
            "freshnessScore": 87.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-pun-02",
        "name": "Ather Grid - Koregaon Park ABC Farms Hub",
        "operator": "Ather Grid",
        "lat": 18.5395,
        "lng": 73.902,
        "address": "ABC Farms Road, Koregaon Park",
        "landmark": "Near ABC Farms Bridge",
        "city": "Pune",
        "state": "Maharashtra",
        "pincode": "411041",
        "rating": 4.7,
        "reviewCount": 106,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Ather Grid",
                "powerKw": 3.3,
                "totalCount": 4,
                "availableCount": 3,
                "pricePerKwh": 0.0,
                "pricePerMin": 1.0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:27:25.324671+00:00",
            "freshnessScore": 93.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-pun-03",
        "name": "ChargeZone - Kalyani Nagar Trump Towers Hub",
        "operator": "ChargeZone",
        "lat": 18.548,
        "lng": 73.905,
        "address": "Bishop's School Road, Kalyani Nagar",
        "landmark": "Trump Towers Commercial Bay",
        "city": "Pune",
        "state": "Maharashtra",
        "pincode": "411099",
        "rating": 4.7,
        "reviewCount": 29,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:56:25.324671+00:00",
            "freshnessScore": 68.8,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-pun-04",
        "name": "Tata Power - Viman Nagar Phoenix Marketcity",
        "operator": "Tata Power",
        "lat": 18.5622,
        "lng": 73.9168,
        "address": "Viman Nagar, Pune-Nagar Road",
        "landmark": "Phoenix Marketcity P2 Bay",
        "city": "Pune",
        "state": "Maharashtra",
        "pincode": "411023",
        "rating": 4.5,
        "reviewCount": 193,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:04:25.324671+00:00",
            "freshnessScore": 75.2,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-pun-05",
        "name": "Statiq - Viman Nagar Symbiosis Road Hub",
        "operator": "Statiq",
        "lat": 18.568,
        "lng": 73.912,
        "address": "Symbiosis Road, Viman Nagar",
        "landmark": "Near Symbiosis Campus",
        "city": "Pune",
        "state": "Maharashtra",
        "pincode": "411061",
        "rating": 4.4,
        "reviewCount": 157,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:54:25.324671+00:00",
            "freshnessScore": 67.19999999999999,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-pun-06",
        "name": "Tata Power - Kharadi EON Free Zone Superhub",
        "operator": "Tata Power",
        "lat": 18.552,
        "lng": 73.951,
        "address": "EON Free Zone, Kharadi",
        "landmark": "EON Phase 1 Gate 2",
        "city": "Pune",
        "state": "Maharashtra",
        "pincode": "411085",
        "rating": 4.6,
        "reviewCount": 58,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 150.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:02:25.324671+00:00",
            "freshnessScore": 73.6,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-pun-07",
        "name": "ChargeZone - Kharadi World Trade Center Hub",
        "operator": "ChargeZone",
        "lat": 18.555,
        "lng": 73.955,
        "address": "WTC Tower 2, Kharadi",
        "landmark": "WTC Podium Fast Bay",
        "city": "Pune",
        "state": "Maharashtra",
        "pincode": "411076",
        "rating": 4.7,
        "reviewCount": 140,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:57:25.324671+00:00",
            "freshnessScore": 69.6,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-pun-08",
        "name": "Tata Power - Magarpatta City Cybercity Tower 4",
        "operator": "Tata Power",
        "lat": 18.514,
        "lng": 73.928,
        "address": "Magarpatta City, Hadapsar",
        "landmark": "Cybercity Tower 4 Parking",
        "city": "Pune",
        "state": "Maharashtra",
        "pincode": "411070",
        "rating": 4.6,
        "reviewCount": 85,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:03:25.324671+00:00",
            "freshnessScore": 74.4,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-pun-09",
        "name": "Statiq - Magarpatta Seasons Mall Superhub",
        "operator": "Statiq",
        "lat": 18.518,
        "lng": 73.931,
        "address": "Seasons Mall, Magarpatta City",
        "landmark": "Lower Ground Fast Bay",
        "city": "Pune",
        "state": "Maharashtra",
        "pincode": "411088",
        "rating": 4.7,
        "reviewCount": 37,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 120.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:31:25.324671+00:00",
            "freshnessScore": 96.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-pun-10",
        "name": "Kazam - Hadapsar Gliding Centre Fast Stop",
        "operator": "Kazam",
        "lat": 18.502,
        "lng": 73.921,
        "address": "Saswad Road, Hadapsar",
        "landmark": "Near Gliding Centre",
        "city": "Pune",
        "state": "Maharashtra",
        "pincode": "411078",
        "rating": 4.8,
        "reviewCount": 153,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 30.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 16.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:23:25.324671+00:00",
            "freshnessScore": 90.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-pun-11",
        "name": "Tata Power - Hinjawadi Phase 1 Infosys Circle",
        "operator": "Tata Power",
        "lat": 18.5912,
        "lng": 73.738,
        "address": "Infosys Circle, Phase 1, Hinjawadi",
        "landmark": "Near Phase 1 Bus Stop",
        "city": "Pune",
        "state": "Maharashtra",
        "pincode": "411036",
        "rating": 4.5,
        "reviewCount": 105,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:27:25.324671+00:00",
            "freshnessScore": 93.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-pun-12",
        "name": "Jio-bp pulse - Hinjawadi Phase 2 Wipro Circle",
        "operator": "Jio-bp pulse",
        "lat": 18.598,
        "lng": 73.715,
        "address": "Wipro Circle, Phase 2, Hinjawadi",
        "landmark": "Techzone Commercial Bay",
        "city": "Pune",
        "state": "Maharashtra",
        "pincode": "411040",
        "rating": 4.5,
        "reviewCount": 25,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:18:25.324671+00:00",
            "freshnessScore": 86.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-pun-13",
        "name": "Statiq - Hinjawadi Phase 3 Megapolis Hub",
        "operator": "Statiq",
        "lat": 18.585,
        "lng": 73.689,
        "address": "Megapolis Circle, Phase 3, Hinjawadi",
        "landmark": "Megapolis Smart City Plaza",
        "city": "Pune",
        "state": "Maharashtra",
        "pincode": "411058",
        "rating": 4.6,
        "reviewCount": 180,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:27:25.324671+00:00",
            "freshnessScore": 93.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-pun-14",
        "name": "Tata Power - Baner Balewadi High Street Hub",
        "operator": "Tata Power",
        "lat": 18.572,
        "lng": 73.774,
        "address": "Balewadi High Street, Baner",
        "landmark": "High Street Commercial Lot",
        "city": "Pune",
        "state": "Maharashtra",
        "pincode": "411099",
        "rating": 4.8,
        "reviewCount": 159,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:11:25.324671+00:00",
            "freshnessScore": 80.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-pun-15",
        "name": "Ather Grid - Baner Pancard Club Road Fast Bay",
        "operator": "Ather Grid",
        "lat": 18.56,
        "lng": 73.785,
        "address": "Pancard Club Rd, Baner",
        "landmark": "Near Baner Hill Trail",
        "city": "Pune",
        "state": "Maharashtra",
        "pincode": "411068",
        "rating": 4.7,
        "reviewCount": 45,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Ather Grid",
                "powerKw": 3.3,
                "totalCount": 4,
                "availableCount": 3,
                "pricePerKwh": 0.0,
                "pricePerMin": 1.0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:08:25.324671+00:00",
            "freshnessScore": 78.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-pun-16",
        "name": "Statiq - Wakad Datta Mandir Road Hub",
        "operator": "Statiq",
        "lat": 18.598,
        "lng": 73.765,
        "address": "Datta Mandir Rd, Shankar Kalat Nagar, Wakad",
        "landmark": "Near Ginger Hotel",
        "city": "Pune",
        "state": "Maharashtra",
        "pincode": "411083",
        "rating": 4.8,
        "reviewCount": 123,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:03:25.324671+00:00",
            "freshnessScore": 74.4,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-pun-17",
        "name": "Zeon Charging - Wakad Bhumkar Chowk Express",
        "operator": "Zeon Charging",
        "lat": 18.605,
        "lng": 73.752,
        "address": "Mumbai-Bengaluru Highway, Bhumkar Chowk",
        "landmark": "Highway Plaza Wakad",
        "city": "Pune",
        "state": "Maharashtra",
        "pincode": "411064",
        "rating": 4.4,
        "reviewCount": 159,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:33:25.324671+00:00",
            "freshnessScore": 98.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-pun-18",
        "name": "Tata Power - Aundh Westend Mall Superhub",
        "operator": "Tata Power",
        "lat": 18.561,
        "lng": 73.808,
        "address": "Westend Mall, DP Road, Aundh",
        "landmark": "Basement Level B1",
        "city": "Pune",
        "state": "Maharashtra",
        "pincode": "411037",
        "rating": 4.5,
        "reviewCount": 58,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 150.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:08:25.324671+00:00",
            "freshnessScore": 78.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-pun-19",
        "name": "Kazam - Pimple Saudagar Kunal Icon Rd",
        "operator": "Kazam",
        "lat": 18.595,
        "lng": 73.792,
        "address": "Kunal Icon Road, Pimple Saudagar",
        "landmark": "Near Roseland Residency",
        "city": "Pune",
        "state": "Maharashtra",
        "pincode": "411029",
        "rating": 4.8,
        "reviewCount": 235,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 30.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 16.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:05:25.324671+00:00",
            "freshnessScore": 76.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-pun-20",
        "name": "Tata Power - Pimpri Auto Cluster Superhub",
        "operator": "Tata Power",
        "lat": 18.638,
        "lng": 73.805,
        "address": "Old Pune-Mumbai Highway, Chinchwad",
        "landmark": "Auto Cluster Exhibition Complex",
        "city": "Pune",
        "state": "Maharashtra",
        "pincode": "411054",
        "rating": 4.5,
        "reviewCount": 61,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 150.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:59:25.324671+00:00",
            "freshnessScore": 71.2,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-pun-21",
        "name": "Zeon Charging - Kothrud Chandani Chowk Fast Stop",
        "operator": "Zeon Charging",
        "lat": 18.508,
        "lng": 73.785,
        "address": "Paud Road, Chandani Chowk, Kothrud",
        "landmark": "Near Chandani Chowk Flyover",
        "city": "Pune",
        "state": "Maharashtra",
        "pincode": "411011",
        "rating": 4.4,
        "reviewCount": 34,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:07:25.324671+00:00",
            "freshnessScore": 77.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-pun-22",
        "name": "Statiq - Kothrud City Pride Multiplex",
        "operator": "Statiq",
        "lat": 18.502,
        "lng": 73.818,
        "address": "City Pride Kothrud, Paud Road",
        "landmark": "Multiplex Open Ground Lot",
        "city": "Pune",
        "state": "Maharashtra",
        "pincode": "411027",
        "rating": 4.9,
        "reviewCount": 37,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:06:25.324671+00:00",
            "freshnessScore": 76.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-pun-23",
        "name": "Tata Power - Shivaji Nagar FC Road Corner",
        "operator": "Tata Power",
        "lat": 18.528,
        "lng": 73.842,
        "address": "Fergusson College Road, Shivaji Nagar",
        "landmark": "Near FC College Main Gate",
        "city": "Pune",
        "state": "Maharashtra",
        "pincode": "411035",
        "rating": 4.7,
        "reviewCount": 121,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:52:25.324671+00:00",
            "freshnessScore": 65.6,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-pun-24",
        "name": "ChargeZone - Senapati Bapat Road Pavilion Mall",
        "operator": "ChargeZone",
        "lat": 18.535,
        "lng": 73.831,
        "address": "The Pavillion Mall, SB Road",
        "landmark": "Basement Parking B2",
        "city": "Pune",
        "state": "Maharashtra",
        "pincode": "411048",
        "rating": 4.7,
        "reviewCount": 214,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:28:25.324671+00:00",
            "freshnessScore": 94.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-pun-25",
        "name": "BESCOM - Swargate Sarasbaug Fast Stop",
        "operator": "BESCOM",
        "lat": 18.502,
        "lng": 73.855,
        "address": "Mitramandal Chowk, Swargate",
        "landmark": "Near Sarasbaug Ganpati",
        "city": "Pune",
        "state": "Maharashtra",
        "pincode": "411034",
        "rating": 4.5,
        "reviewCount": 31,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 8.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:28:25.324671+00:00",
            "freshnessScore": 94.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-pun-26",
        "name": "Tata Power - Pune Airport Lohegaon Parking",
        "operator": "Tata Power",
        "lat": 18.58,
        "lng": 73.9195,
        "address": "Airport Road, Lohegaon, Pune",
        "landmark": "AeroMall MLCP Fast Bay",
        "city": "Pune",
        "state": "Maharashtra",
        "pincode": "411065",
        "rating": 4.8,
        "reviewCount": 185,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:15:25.324671+00:00",
            "freshnessScore": 84.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-pun-27",
        "name": "Statiq - Camp MG Road Plaza",
        "operator": "Statiq",
        "lat": 18.518,
        "lng": 73.878,
        "address": "MG Road, Pune Cantonment, Camp",
        "landmark": "Near Aurora Towers",
        "city": "Pune",
        "state": "Maharashtra",
        "pincode": "411066",
        "rating": 4.9,
        "reviewCount": 90,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:51:25.324671+00:00",
            "freshnessScore": 64.8,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-pun-28",
        "name": "Jio-bp pulse - Bavdhan Crystal Honda Junction",
        "operator": "Jio-bp pulse",
        "lat": 18.512,
        "lng": 73.768,
        "address": "Paud Road, Bavdhan Khurd",
        "landmark": "Near Mumbai Highway Exit",
        "city": "Pune",
        "state": "Maharashtra",
        "pincode": "411062",
        "rating": 4.7,
        "reviewCount": 163,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:33:25.324671+00:00",
            "freshnessScore": 98.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-pun-29",
        "name": "Tata Power - Nigdi Pradhikaran Fast Stop",
        "operator": "Tata Power",
        "lat": 18.662,
        "lng": 73.768,
        "address": "Sector 24, Pradhikaran, Nigdi",
        "landmark": "Near Appu Ghar",
        "city": "Pune",
        "state": "Maharashtra",
        "pincode": "411096",
        "rating": 4.5,
        "reviewCount": 153,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:18:25.324671+00:00",
            "freshnessScore": 86.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-pun-30",
        "name": "Zeon Charging - Chakan Industrial Fast Corridor",
        "operator": "Zeon Charging",
        "lat": 18.755,
        "lng": 73.855,
        "address": "Talegaon-Chakan Rd, MIDC Phase 2",
        "landmark": "Near Volkswagen Plant",
        "city": "Pune",
        "state": "Maharashtra",
        "pincode": "411068",
        "rating": 4.5,
        "reviewCount": 195,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:58:25.324671+00:00",
            "freshnessScore": 70.4,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-che-01",
        "name": "Tata Power - T. Nagar Express Avenue Superhub",
        "operator": "Tata Power",
        "lat": 13.059,
        "lng": 80.264,
        "address": "Club House Road, Royapettah / T. Nagar",
        "landmark": "Express Avenue Gate 2 Parking",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "pincode": "600075",
        "rating": 4.9,
        "reviewCount": 239,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 150.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 3,
            "lastReportedAt": "2026-08-16T07:25:25.324671+00:00",
            "freshnessScore": 92.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-che-02",
        "name": "Ather Grid - T. Nagar Pondy Bazaar Fast Bay",
        "operator": "Ather Grid",
        "lat": 13.041,
        "lng": 80.235,
        "address": "Pondy Bazaar Pedestrian Plaza, T. Nagar",
        "landmark": "Near Panagal Park",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "pincode": "600099",
        "rating": 4.4,
        "reviewCount": 212,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Ather Grid",
                "powerKw": 3.3,
                "totalCount": 4,
                "availableCount": 3,
                "pricePerKwh": 0.0,
                "pricePerMin": 1.0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 1,
            "lastReportedAt": "2026-08-16T07:06:25.324671+00:00",
            "freshnessScore": 76.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-che-03",
        "name": "Statiq - Nungambakkam High Road Plaza",
        "operator": "Statiq",
        "lat": 13.061,
        "lng": 80.242,
        "address": "Nungambakkam High Road",
        "landmark": "Near The Park Chennai",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "pincode": "600033",
        "rating": 4.6,
        "reviewCount": 134,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 1,
            "lastReportedAt": "2026-08-16T07:06:25.324671+00:00",
            "freshnessScore": 76.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-che-04",
        "name": "Tata Power - Mount Road Anna Salai Spencer Plaza",
        "operator": "Tata Power",
        "lat": 13.062,
        "lng": 80.258,
        "address": "769 Anna Salai, Mount Road",
        "landmark": "Spencer Plaza Phase 1 Ground",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "pincode": "600038",
        "rating": 4.7,
        "reviewCount": 113,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:30:25.324671+00:00",
            "freshnessScore": 96.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-che-05",
        "name": "BESCOM - Mylapore Luz Corner Hub",
        "operator": "BESCOM",
        "lat": 13.035,
        "lng": 80.268,
        "address": "Luz Church Road, Mylapore",
        "landmark": "Near Kapaleeshwarar Temple",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "pincode": "600067",
        "rating": 4.6,
        "reviewCount": 46,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 8.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:53:25.324671+00:00",
            "freshnessScore": 66.4,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-che-06",
        "name": "Ather Grid - Alwarpet TTK Road Cafe Stop",
        "operator": "Ather Grid",
        "lat": 13.038,
        "lng": 80.251,
        "address": "TTK Road, Alwarpet",
        "landmark": "Near Music Academy",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "pincode": "600089",
        "rating": 4.9,
        "reviewCount": 179,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Ather Grid",
                "powerKw": 3.3,
                "totalCount": 4,
                "availableCount": 3,
                "pricePerKwh": 0.0,
                "pricePerMin": 1.0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 1,
            "lastReportedAt": "2026-08-16T07:02:25.324671+00:00",
            "freshnessScore": 73.6,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-che-07",
        "name": "Tata Power - Guindy Olympia Tech Park Superhub",
        "operator": "Tata Power",
        "lat": 13.011,
        "lng": 80.208,
        "address": "1 SIDCO Industrial Estate, Guindy",
        "landmark": "Olympia Tech Park Podium",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "pincode": "600057",
        "rating": 4.5,
        "reviewCount": 194,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 150.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:56:25.324671+00:00",
            "freshnessScore": 68.8,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-che-08",
        "name": "Statiq - Guindy Race Course Road Plaza",
        "operator": "Statiq",
        "lat": 13.008,
        "lng": 80.215,
        "address": "Race Course Road, Guindy",
        "landmark": "Near Guindy Metro Station",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "pincode": "600045",
        "rating": 4.4,
        "reviewCount": 89,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:15:25.324671+00:00",
            "freshnessScore": 84.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-che-09",
        "name": "Tata Power - Adyar Kasturba Nagar Hub",
        "operator": "Tata Power",
        "lat": 13.005,
        "lng": 80.255,
        "address": "1st Main Road, Kasturba Nagar, Adyar",
        "landmark": "Near Adyar Signal",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "pincode": "600030",
        "rating": 4.7,
        "reviewCount": 133,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:05:25.324671+00:00",
            "freshnessScore": 76.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-che-10",
        "name": "Ather Grid - Besant Nagar Elliot's Beach Stop",
        "operator": "Ather Grid",
        "lat": 12.998,
        "lng": 80.268,
        "address": "6th Avenue, Elliot's Beach, Besant Nagar",
        "landmark": "Near Schmidt Memorial",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "pincode": "600077",
        "rating": 4.5,
        "reviewCount": 104,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Ather Grid",
                "powerKw": 3.3,
                "totalCount": 4,
                "availableCount": 3,
                "pricePerKwh": 0.0,
                "pricePerMin": 1.0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:10:25.324671+00:00",
            "freshnessScore": 80.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-che-11",
        "name": "Jio-bp pulse - ECR Neelankarai Fast Bay",
        "operator": "Jio-bp pulse",
        "lat": 12.948,
        "lng": 80.258,
        "address": "East Coast Road, Neelankarai",
        "landmark": "Near Prarthana Drive-in",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "pincode": "600047",
        "rating": 4.7,
        "reviewCount": 90,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:57:25.324671+00:00",
            "freshnessScore": 69.6,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-che-12",
        "name": "Zeon Charging - ECR Akkarai Beach Hub",
        "operator": "Zeon Charging",
        "lat": 12.905,
        "lng": 80.248,
        "address": "East Coast Road, Akkarai",
        "landmark": "Near Waterman Surfing",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "pincode": "600049",
        "rating": 4.6,
        "reviewCount": 182,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 2,
            "lastReportedAt": "2026-08-16T07:13:25.324671+00:00",
            "freshnessScore": 82.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-che-13",
        "name": "Tata Power - OMR IT Corridor SRP Tools Superhub",
        "operator": "Tata Power",
        "lat": 12.981,
        "lng": 80.245,
        "address": "Rajiv Gandhi Salai OMR, Thiruvanmiyur",
        "landmark": "SRP Tools Junction",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "pincode": "600032",
        "rating": 4.7,
        "reviewCount": 77,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 150.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:17:25.324671+00:00",
            "freshnessScore": 85.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-che-14",
        "name": "ChargeZone - OMR Perungudi World Trade Center",
        "operator": "ChargeZone",
        "lat": 12.965,
        "lng": 80.242,
        "address": "WTC Complex, OMR Perungudi",
        "landmark": "Tower 1 Fast Bay",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "pincode": "600099",
        "rating": 4.5,
        "reviewCount": 111,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 2,
            "lastReportedAt": "2026-08-16T07:01:25.324671+00:00",
            "freshnessScore": 72.8,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-che-15",
        "name": "Statiq - OMR Thoraipakkam BSR Mall",
        "operator": "Statiq",
        "lat": 12.942,
        "lng": 80.235,
        "address": "OMR Road, Thoraipakkam",
        "landmark": "BSR Mall Ground Level",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "pincode": "600096",
        "rating": 4.8,
        "reviewCount": 179,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:24:25.324671+00:00",
            "freshnessScore": 91.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-che-16",
        "name": "Tata Power - OMR Sholinganallur ELCOT SEZ",
        "operator": "Tata Power",
        "lat": 12.901,
        "lng": 80.228,
        "address": "ELCOT SEZ, Sholinganallur",
        "landmark": "Wipro Circle Gateway",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "pincode": "600069",
        "rating": 4.5,
        "reviewCount": 148,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:26:25.324671+00:00",
            "freshnessScore": 92.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-che-17",
        "name": "Statiq - OMR Navalur Marina Mall Hub",
        "operator": "Statiq",
        "lat": 12.848,
        "lng": 80.225,
        "address": "Marina Mall, Egattur, OMR Navalur",
        "landmark": "Basement Parking B2",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "pincode": "600078",
        "rating": 4.6,
        "reviewCount": 48,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:32:25.324671+00:00",
            "freshnessScore": 97.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-che-18",
        "name": "Zeon Charging - OMR Siruseri SIPCOT Tech Park",
        "operator": "Zeon Charging",
        "lat": 12.825,
        "lng": 80.218,
        "address": "SIPCOT IT Park Main Gate, Siruseri",
        "landmark": "Near TCS Siruseri",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "pincode": "600084",
        "rating": 4.7,
        "reviewCount": 156,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:19:25.324671+00:00",
            "freshnessScore": 87.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-che-19",
        "name": "Tata Power - Velachery Phoenix Marketcity Hub",
        "operator": "Tata Power",
        "lat": 12.991,
        "lng": 80.216,
        "address": "142 Velachery Main Road",
        "landmark": "Phoenix Marketcity P3 Bay",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "pincode": "600022",
        "rating": 4.5,
        "reviewCount": 146,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:16:25.324671+00:00",
            "freshnessScore": 84.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-che-20",
        "name": "Tata Power - Anna Nagar 2nd Avenue Roundtana",
        "operator": "Tata Power",
        "lat": 13.085,
        "lng": 80.212,
        "address": "2nd Avenue, Anna Nagar",
        "landmark": "Near Anna Nagar Roundtana",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "pincode": "600042",
        "rating": 4.4,
        "reviewCount": 237,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:54:25.324671+00:00",
            "freshnessScore": 67.19999999999999,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-che-21",
        "name": "Statiq - Anna Nagar VR Chennai Superhub",
        "operator": "Statiq",
        "lat": 13.088,
        "lng": 80.198,
        "address": "Jawaharlal Nehru Road, Anna Nagar West",
        "landmark": "VR Chennai P2 Bay",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "pincode": "600088",
        "rating": 4.8,
        "reviewCount": 167,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 120.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:16:25.324671+00:00",
            "freshnessScore": 84.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-che-22",
        "name": "BESCOM - Kilpauk Medical College Hub",
        "operator": "BESCOM",
        "lat": 13.081,
        "lng": 80.245,
        "address": "EVR Periyar Salai, Kilpauk",
        "landmark": "Near Kilpauk Metro",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "pincode": "600038",
        "rating": 4.6,
        "reviewCount": 182,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 8.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:32:25.324671+00:00",
            "freshnessScore": 97.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-che-23",
        "name": "Tata Power - Vadapalani Forum Vijaya Mall",
        "operator": "Tata Power",
        "lat": 13.051,
        "lng": 80.208,
        "address": "183 NSK Salai, Vadapalani",
        "landmark": "Forum Vijaya Mall Basement",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "pincode": "600084",
        "rating": 4.6,
        "reviewCount": 113,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:05:25.324671+00:00",
            "freshnessScore": 76.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-che-24",
        "name": "ChargeZone - Porur DLF Cybercity Hub",
        "operator": "ChargeZone",
        "lat": 13.032,
        "lng": 80.162,
        "address": "Mount Poonamallee Rd, Manapakkam, Porur",
        "landmark": "DLF Cybercity Gate 3",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "pincode": "600071",
        "rating": 4.8,
        "reviewCount": 91,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:30:25.324671+00:00",
            "freshnessScore": 96.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-che-25",
        "name": "Kazam - Porur Ramachandra Medical Plaza",
        "operator": "Kazam",
        "lat": 13.038,
        "lng": 80.145,
        "address": "Ramachandra Nagar, Porur",
        "landmark": "Opposite Hospital Gate",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "pincode": "600030",
        "rating": 4.5,
        "reviewCount": 69,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 30.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 16.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:05:25.324671+00:00",
            "freshnessScore": 76.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-che-26",
        "name": "Tata Power - Chennai Intl Airport Terminal 1 Hub",
        "operator": "Tata Power",
        "lat": 12.9855,
        "lng": 80.1685,
        "address": "GST Road, Meenambakkam, Chennai",
        "landmark": "MLCP Level 1 Domestic Terminal",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "pincode": "600020",
        "rating": 4.8,
        "reviewCount": 220,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:28:25.324671+00:00",
            "freshnessScore": 94.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-che-27",
        "name": "Statiq - Chennai Intl Airport Terminal 4 Hub",
        "operator": "Statiq",
        "lat": 12.981,
        "lng": 80.164,
        "address": "International Terminal Forecourt, Chennai Airport",
        "landmark": "T4 VIP EV Bay",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "pincode": "600028",
        "rating": 4.7,
        "reviewCount": 85,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:28:25.324671+00:00",
            "freshnessScore": 94.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-che-28",
        "name": "Zeon Charging - Tambaram GST Road Fast Stop",
        "operator": "Zeon Charging",
        "lat": 12.925,
        "lng": 80.118,
        "address": "Grand Southern Trunk Rd, Tambaram",
        "landmark": "Near Tambaram Sanatorium Metro",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "pincode": "600026",
        "rating": 4.5,
        "reviewCount": 141,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 1,
            "lastReportedAt": "2026-08-16T07:27:25.324671+00:00",
            "freshnessScore": 93.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-che-29",
        "name": "Jio-bp pulse - Chromepet Grand Southern Trunk",
        "operator": "Jio-bp pulse",
        "lat": 12.951,
        "lng": 80.141,
        "address": "GST Road, Chromepet",
        "landmark": "Near Saravana Stores",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "pincode": "600079",
        "rating": 4.7,
        "reviewCount": 114,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:52:25.324671+00:00",
            "freshnessScore": 65.6,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-che-30",
        "name": "Tata Power - Ambattur Industrial Estate Hub",
        "operator": "Tata Power",
        "lat": 13.102,
        "lng": 80.168,
        "address": "Ambattur Industrial Estate 3rd Phase",
        "landmark": "Near Telephone Exchange",
        "city": "Chennai",
        "state": "Tamil Nadu",
        "pincode": "600013",
        "rating": 4.8,
        "reviewCount": 51,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:10:25.324671+00:00",
            "freshnessScore": 80.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-kol-01",
        "name": "Tata Power - Salt Lake Sector V Webel Superhub",
        "operator": "Tata Power",
        "lat": 22.5735,
        "lng": 88.433,
        "address": "Webel Bhavan, Block EP&GP, Sector V, Salt Lake",
        "landmark": "Near Webel More",
        "city": "Kolkata",
        "state": "West Bengal",
        "pincode": "700024",
        "rating": 4.8,
        "reviewCount": 47,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 150.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:12:25.324671+00:00",
            "freshnessScore": 81.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-kol-02",
        "name": "Statiq - Salt Lake Sector V Godrej Genesis",
        "operator": "Statiq",
        "lat": 22.578,
        "lng": 88.435,
        "address": "Godrej Genesis, EP Block, Sector V",
        "landmark": "Ground Commercial Bay",
        "city": "Kolkata",
        "state": "West Bengal",
        "pincode": "700037",
        "rating": 4.6,
        "reviewCount": 48,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:59:25.324671+00:00",
            "freshnessScore": 71.2,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-kol-03",
        "name": "ChargeZone - Salt Lake Sector V Ecospace Hub",
        "operator": "ChargeZone",
        "lat": 22.585,
        "lng": 88.468,
        "address": "Ecospace Business Park, Action Area 2",
        "landmark": "Ecospace Gate 1",
        "city": "Kolkata",
        "state": "West Bengal",
        "pincode": "700072",
        "rating": 4.6,
        "reviewCount": 117,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 1,
            "lastReportedAt": "2026-08-16T07:04:25.324671+00:00",
            "freshnessScore": 75.2,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-kol-04",
        "name": "Tata Power - City Centre 1 Salt Lake Hub",
        "operator": "Tata Power",
        "lat": 22.588,
        "lng": 88.408,
        "address": "DC Block, Sector 1, Salt Lake City",
        "landmark": "City Centre 1 Open Ground",
        "city": "Kolkata",
        "state": "West Bengal",
        "pincode": "700035",
        "rating": 4.6,
        "reviewCount": 228,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:55:25.324671+00:00",
            "freshnessScore": 68.0,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-kol-05",
        "name": "Ather Grid - Salt Lake Stadium Gate 3 Fast Stop",
        "operator": "Ather Grid",
        "lat": 22.569,
        "lng": 88.405,
        "address": "Salt Lake Stadium VIP Gate, EM Bypass",
        "landmark": "Near Yuba Bharati Krirangan",
        "city": "Kolkata",
        "state": "West Bengal",
        "pincode": "700052",
        "rating": 4.6,
        "reviewCount": 66,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Ather Grid",
                "powerKw": 3.3,
                "totalCount": 4,
                "availableCount": 3,
                "pricePerKwh": 0.0,
                "pricePerMin": 1.0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:16:25.324671+00:00",
            "freshnessScore": 84.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-kol-06",
        "name": "Tata Power - New Town Biswa Bangla Gate Superhub",
        "operator": "Tata Power",
        "lat": 22.589,
        "lng": 88.472,
        "address": "Major Arterial Road, Action Area 1, New Town",
        "landmark": "Under Biswa Bangla Gate",
        "city": "Kolkata",
        "state": "West Bengal",
        "pincode": "700031",
        "rating": 4.5,
        "reviewCount": 175,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 150.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:01:25.324671+00:00",
            "freshnessScore": 72.8,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-kol-07",
        "name": "Statiq - New Town Eco Park Gate 2 Hub",
        "operator": "Statiq",
        "lat": 22.602,
        "lng": 88.468,
        "address": "Eco Tourism Park, Major Arterial Road",
        "landmark": "Eco Park Gate 2 Parking",
        "city": "Kolkata",
        "state": "West Bengal",
        "pincode": "700027",
        "rating": 4.4,
        "reviewCount": 204,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:06:25.324671+00:00",
            "freshnessScore": 76.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-kol-08",
        "name": "Tata Power - City Centre 2 Rajarhat Hub",
        "operator": "Tata Power",
        "lat": 22.628,
        "lng": 88.455,
        "address": "Action Area II D, Rajarhat",
        "landmark": "City Centre 2 P1 Bay",
        "city": "Kolkata",
        "state": "West Bengal",
        "pincode": "700030",
        "rating": 4.8,
        "reviewCount": 114,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:20:25.324671+00:00",
            "freshnessScore": 88.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-kol-09",
        "name": "ChargeZone - New Town Tata Medical Center Bay",
        "operator": "ChargeZone",
        "lat": 22.568,
        "lng": 88.485,
        "address": "14 MAR, Action Area II, New Town",
        "landmark": "Near Tata Medical Center",
        "city": "Kolkata",
        "state": "West Bengal",
        "pincode": "700087",
        "rating": 4.8,
        "reviewCount": 190,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:20:25.324671+00:00",
            "freshnessScore": 88.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-kol-10",
        "name": "Jio-bp pulse - Chinar Park Rajarhat Crossing",
        "operator": "Jio-bp pulse",
        "lat": 22.625,
        "lng": 88.441,
        "address": "Chinar Park Crossing, Rajarhat Main Rd",
        "landmark": "Near Holiday Inn",
        "city": "Kolkata",
        "state": "West Bengal",
        "pincode": "700020",
        "rating": 4.8,
        "reviewCount": 27,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:08:25.324671+00:00",
            "freshnessScore": 78.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-kol-11",
        "name": "Tata Power - Park Street Flurys Corner Hub",
        "operator": "Tata Power",
        "lat": 22.553,
        "lng": 88.352,
        "address": "18 Park Street, Central Kolkata",
        "landmark": "Near Flurys / Stephen Court",
        "city": "Kolkata",
        "state": "West Bengal",
        "pincode": "700025",
        "rating": 4.7,
        "reviewCount": 168,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:57:25.324671+00:00",
            "freshnessScore": 69.6,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-kol-12",
        "name": "Statiq - Camac Street Galleria Fast Bay",
        "operator": "Statiq",
        "lat": 22.548,
        "lng": 88.355,
        "address": "Camac Street, Elgin, Kolkata",
        "landmark": "Galleria Mall Ground Lot",
        "city": "Kolkata",
        "state": "West Bengal",
        "pincode": "700046",
        "rating": 4.4,
        "reviewCount": 97,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:53:25.324671+00:00",
            "freshnessScore": 66.4,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-kol-13",
        "name": "Tata Power - South City Mall Prince Anwar Shah",
        "operator": "Tata Power",
        "lat": 22.498,
        "lng": 88.362,
        "address": "375 Prince Anwar Shah Road, Jadavpur",
        "landmark": "Multi-Level Car Parking P3",
        "city": "Kolkata",
        "state": "West Bengal",
        "pincode": "700065",
        "rating": 4.7,
        "reviewCount": 209,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:30:25.324671+00:00",
            "freshnessScore": 96.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-kol-14",
        "name": "Ather Grid - Ballygunge Circular Road Hub",
        "operator": "Ather Grid",
        "lat": 22.528,
        "lng": 88.361,
        "address": "Ballygunge Circular Rd, Rowland Row",
        "landmark": "Near CCFC Club",
        "city": "Kolkata",
        "state": "West Bengal",
        "pincode": "700039",
        "rating": 4.5,
        "reviewCount": 78,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Ather Grid",
                "powerKw": 3.3,
                "totalCount": 4,
                "availableCount": 2,
                "pricePerKwh": 0.0,
                "pricePerMin": 1.0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:59:25.324671+00:00",
            "freshnessScore": 71.2,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-kol-15",
        "name": "Tata Power - Alipore Horticultural Garden Stop",
        "operator": "Tata Power",
        "lat": 22.532,
        "lng": 88.331,
        "address": "National Library Ave, Alipore",
        "landmark": "Near Zoo Main Gate",
        "city": "Kolkata",
        "state": "West Bengal",
        "pincode": "700085",
        "rating": 4.7,
        "reviewCount": 232,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:24:25.324671+00:00",
            "freshnessScore": 91.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-kol-16",
        "name": "BESCOM - Victoria Memorial Rabindra Sadan",
        "operator": "BESCOM",
        "lat": 22.542,
        "lng": 88.342,
        "address": "Cathedral Road, Maidan, Kolkata",
        "landmark": "Near Rabindra Sadan Metro",
        "city": "Kolkata",
        "state": "West Bengal",
        "pincode": "700050",
        "rating": 4.4,
        "reviewCount": 128,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 8.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:17:25.324671+00:00",
            "freshnessScore": 85.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-kol-17",
        "name": "Kazam - Bhawanipur Ashutosh Mukherjee Rd",
        "operator": "Kazam",
        "lat": 22.525,
        "lng": 88.348,
        "address": "Ashutosh Mukherjee Rd, Bhawanipur",
        "landmark": "Near Forum Mall Elgin",
        "city": "Kolkata",
        "state": "West Bengal",
        "pincode": "700056",
        "rating": 4.8,
        "reviewCount": 164,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 30.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 16.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:04:25.324671+00:00",
            "freshnessScore": 75.2,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-kol-18",
        "name": "Ather Grid - Gariahat Crossing Fast Bay",
        "operator": "Ather Grid",
        "lat": 22.518,
        "lng": 88.368,
        "address": "Gariahat Rd, Ekdalia, Kolkata",
        "landmark": "Near Gariahat Flyover",
        "city": "Kolkata",
        "state": "West Bengal",
        "pincode": "700089",
        "rating": 4.7,
        "reviewCount": 68,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Ather Grid",
                "powerKw": 3.3,
                "totalCount": 4,
                "availableCount": 3,
                "pricePerKwh": 0.0,
                "pricePerMin": 1.0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 2,
            "lastReportedAt": "2026-08-16T07:26:25.324671+00:00",
            "freshnessScore": 92.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-kol-19",
        "name": "Tata Power - EM Bypass Science City Hub",
        "operator": "Tata Power",
        "lat": 22.538,
        "lng": 88.395,
        "address": "JBS Haldane Avenue, EM Bypass",
        "landmark": "Science City Grounds",
        "city": "Kolkata",
        "state": "West Bengal",
        "pincode": "700088",
        "rating": 4.5,
        "reviewCount": 177,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:29:25.324671+00:00",
            "freshnessScore": 95.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-kol-20",
        "name": "Statiq - EM Bypass Ruby Hospital Superhub",
        "operator": "Statiq",
        "lat": 22.512,
        "lng": 88.401,
        "address": "Ruby General Hospital Crossing, Kasba",
        "landmark": "Near Ruby Crossing Flyover",
        "city": "Kolkata",
        "state": "West Bengal",
        "pincode": "700045",
        "rating": 4.8,
        "reviewCount": 92,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 120.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:23:25.324671+00:00",
            "freshnessScore": 90.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-kol-21",
        "name": "Tata Power - Howrah Railway Station Plaza",
        "operator": "Tata Power",
        "lat": 22.585,
        "lng": 88.341,
        "address": "Station Approach Road, Howrah",
        "landmark": "Howrah New Complex Parking",
        "city": "Kolkata",
        "state": "West Bengal",
        "pincode": "700088",
        "rating": 4.6,
        "reviewCount": 195,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:29:25.324671+00:00",
            "freshnessScore": 95.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-kol-22",
        "name": "Tata Power - NSCBI Dum Dum Airport Superhub",
        "operator": "Tata Power",
        "lat": 22.652,
        "lng": 88.446,
        "address": "Netaji Subhash Chandra Bose Intl Airport",
        "landmark": "MLCP Level 1 Domestic Terminal",
        "city": "Kolkata",
        "state": "West Bengal",
        "pincode": "700012",
        "rating": 4.6,
        "reviewCount": 55,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 150.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:19:25.324671+00:00",
            "freshnessScore": 87.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-kol-23",
        "name": "Zeon Charging - Barasat National Highway Hub",
        "operator": "Zeon Charging",
        "lat": 22.721,
        "lng": 88.482,
        "address": "Jessore Road, NH12, Barasat",
        "landmark": "Near Duckbungalow More",
        "city": "Kolkata",
        "state": "West Bengal",
        "pincode": "700095",
        "rating": 4.5,
        "reviewCount": 182,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:51:25.324671+00:00",
            "freshnessScore": 64.8,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-kol-24",
        "name": "Kazam - Garia Metro Terminal Hub",
        "operator": "Kazam",
        "lat": 22.468,
        "lng": 88.391,
        "address": "Kavi Subhash Metro Station, Garia",
        "landmark": "Ground Station Lot",
        "city": "Kolkata",
        "state": "West Bengal",
        "pincode": "700029",
        "rating": 4.9,
        "reviewCount": 56,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 30.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 16.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:06:25.324671+00:00",
            "freshnessScore": 76.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-kol-25",
        "name": "Statiq - Tollygunge Karunamoyee Club",
        "operator": "Statiq",
        "lat": 22.495,
        "lng": 88.345,
        "address": "Netaji Subhash Chandra Bose Rd, Tollygunge",
        "landmark": "Near Tollygunge Metro",
        "city": "Kolkata",
        "state": "West Bengal",
        "pincode": "700064",
        "rating": 4.6,
        "reviewCount": 41,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:59:25.324671+00:00",
            "freshnessScore": 71.2,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ahd-01",
        "name": "Tata Power - SG Highway Iscon Cross Roads Hub",
        "operator": "Tata Power",
        "lat": 23.028,
        "lng": 72.508,
        "address": "Iscon Mega Mall, SG Highway, Bodakdev",
        "landmark": "Iscon Cross Roads Parking",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "pincode": "380022",
        "rating": 4.8,
        "reviewCount": 148,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:25:25.324671+00:00",
            "freshnessScore": 92.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ahd-02",
        "name": "Statiq - SG Highway Sindhu Bhavan Road",
        "operator": "Statiq",
        "lat": 23.045,
        "lng": 72.501,
        "address": "Sindhu Bhavan Marg, Bodakdev",
        "landmark": "Near Taj Skyline",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "pincode": "380081",
        "rating": 4.6,
        "reviewCount": 214,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:26:25.324671+00:00",
            "freshnessScore": 92.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ahd-03",
        "name": "ChargeZone - Bodakdev Rajpath Club Superhub",
        "operator": "ChargeZone",
        "lat": 23.038,
        "lng": 72.512,
        "address": "SG Highway, Opposite Rajpath Club",
        "landmark": "Executive EV Plaza",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "pincode": "380036",
        "rating": 4.4,
        "reviewCount": 239,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 120.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:22:25.324671+00:00",
            "freshnessScore": 89.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ahd-04",
        "name": "Tata Power - Prahlad Nagar Garden Road Plaza",
        "operator": "Tata Power",
        "lat": 23.011,
        "lng": 72.51,
        "address": "100 Feet Anandnagar Rd, Prahlad Nagar",
        "landmark": "Near Prahlad Nagar Garden",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "pincode": "380029",
        "rating": 4.9,
        "reviewCount": 156,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:14:25.324671+00:00",
            "freshnessScore": 83.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ahd-05",
        "name": "Tata Power - Vastrapur Ahmedabad One Mall Hub",
        "operator": "Tata Power",
        "lat": 23.039,
        "lng": 72.531,
        "address": "AlphaOne Mall, Vastrapur Lake",
        "landmark": "Lower Ground Fast Bay",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "pincode": "380089",
        "rating": 4.8,
        "reviewCount": 221,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:09:25.324671+00:00",
            "freshnessScore": 79.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ahd-06",
        "name": "Ather Grid - Navrangpura CG Road Fast Bay",
        "operator": "Ather Grid",
        "lat": 23.032,
        "lng": 72.558,
        "address": "Chimanlal Girdharlal Rd, Navrangpura",
        "landmark": "Near Municipal Market",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "pincode": "380083",
        "rating": 4.6,
        "reviewCount": 187,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Ather Grid",
                "powerKw": 3.3,
                "totalCount": 4,
                "availableCount": 3,
                "pricePerKwh": 0.0,
                "pricePerMin": 1.0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 3,
            "lastReportedAt": "2026-08-16T07:17:25.324671+00:00",
            "freshnessScore": 85.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ahd-07",
        "name": "Statiq - Satellite Shyamal Cross Roads",
        "operator": "Statiq",
        "lat": 23.015,
        "lng": 72.528,
        "address": "132 Feet Ring Road, Satellite",
        "landmark": "Shyamal Cross Roads Lot",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "pincode": "380011",
        "rating": 4.4,
        "reviewCount": 193,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:11:25.324671+00:00",
            "freshnessScore": 80.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ahd-08",
        "name": "Tata Power - Sabarmati Riverfront West Promenade",
        "operator": "Tata Power",
        "lat": 23.035,
        "lng": 72.575,
        "address": "Riverfront West, Usmanpura",
        "landmark": "Riverfront Sports Complex Lot",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "pincode": "380093",
        "rating": 4.7,
        "reviewCount": 131,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:25:25.324671+00:00",
            "freshnessScore": 92.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ahd-09",
        "name": "Jio-bp pulse - Science City Road Fast Hub",
        "operator": "Jio-bp pulse",
        "lat": 23.078,
        "lng": 72.502,
        "address": "Science City Rd, Sola, Ahmedabad",
        "landmark": "Near Science City Gate",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "pincode": "380020",
        "rating": 4.5,
        "reviewCount": 44,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:59:25.324671+00:00",
            "freshnessScore": 71.2,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ahd-10",
        "name": "Statiq - Thaltej Metro Station Superhub",
        "operator": "Statiq",
        "lat": 23.051,
        "lng": 72.518,
        "address": "Drive In Road, Thaltej",
        "landmark": "Thaltej Metro Ground Lot",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "pincode": "380023",
        "rating": 4.7,
        "reviewCount": 231,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 120.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:10:25.324671+00:00",
            "freshnessScore": 80.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ahd-11",
        "name": "Tata Power - Ellisbridge Ashram Road Hub",
        "operator": "Tata Power",
        "lat": 23.021,
        "lng": 72.571,
        "address": "Ashram Road, Ellisbridge",
        "landmark": "Near Town Hall",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "pincode": "380040",
        "rating": 4.4,
        "reviewCount": 121,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 1,
            "lastReportedAt": "2026-08-16T06:53:25.324671+00:00",
            "freshnessScore": 66.4,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ahd-12",
        "name": "Kazam - Chandkheda SGVP Circle Fast Bay",
        "operator": "Kazam",
        "lat": 23.112,
        "lng": 72.585,
        "address": "Visat-Gandhinagar Highway, Chandkheda",
        "landmark": "Near SGVP International School",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "pincode": "380012",
        "rating": 4.5,
        "reviewCount": 176,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 30.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 16.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:51:25.324671+00:00",
            "freshnessScore": 64.8,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ahd-13",
        "name": "Tata Power - SVP International Airport Terminal 1",
        "operator": "Tata Power",
        "lat": 23.075,
        "lng": 72.628,
        "address": "Hansol, Ahmedabad",
        "landmark": "Terminal 1 Domestic Car Park",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "pincode": "380071",
        "rating": 4.9,
        "reviewCount": 203,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 1,
            "lastReportedAt": "2026-08-16T07:25:25.324671+00:00",
            "freshnessScore": 92.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ahd-14",
        "name": "BESCOM - Maninagar Kankaria Lake Hub",
        "operator": "BESCOM",
        "lat": 22.998,
        "lng": 72.598,
        "address": "Kankaria Lake Gate 3, Maninagar",
        "landmark": "Kankaria Zoo Parking",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "pincode": "380070",
        "rating": 4.8,
        "reviewCount": 85,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 8.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 2,
            "lastReportedAt": "2026-08-16T07:29:25.324671+00:00",
            "freshnessScore": 95.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ahd-15",
        "name": "Zeon Charging - Bopal 200ft SP Ring Road Stop",
        "operator": "Zeon Charging",
        "lat": 23.035,
        "lng": 72.468,
        "address": "Sardar Patel Ring Road, South Bopal",
        "landmark": "Near Bopal Flyover",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "pincode": "380071",
        "rating": 4.8,
        "reviewCount": 106,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:52:25.324671+00:00",
            "freshnessScore": 65.6,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ahd-16",
        "name": "ChargeZone - GIFT City Tower 1 Processing Zone",
        "operator": "ChargeZone",
        "lat": 23.158,
        "lng": 72.685,
        "address": "Building 53A, Block 53, GIFT City",
        "landmark": "Tower 1 Basement EV Bay",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "pincode": "380081",
        "rating": 4.6,
        "reviewCount": 174,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:00:25.324671+00:00",
            "freshnessScore": 72.0,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ahd-17",
        "name": "Tata Power - GIFT City Grand Mercure Superhub",
        "operator": "Tata Power",
        "lat": 23.162,
        "lng": 72.681,
        "address": "GIFT City Club & Resort Rd",
        "landmark": "Grand Mercure Executive Lot",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "pincode": "380090",
        "rating": 4.5,
        "reviewCount": 36,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 150.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:13:25.324671+00:00",
            "freshnessScore": 82.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ahd-18",
        "name": "Statiq - Infocity Complex Gandhinagar",
        "operator": "Statiq",
        "lat": 23.195,
        "lng": 72.635,
        "address": "Infocity Gate 1, DA-IICT Road, Gandhinagar",
        "landmark": "Infocity Superhub",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "pincode": "380089",
        "rating": 4.6,
        "reviewCount": 238,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:23:25.324671+00:00",
            "freshnessScore": 90.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ahd-19",
        "name": "Tata Power - Gandhinagar Sector 11 Secretariat",
        "operator": "Tata Power",
        "lat": 23.218,
        "lng": 72.651,
        "address": "CH Road, Sector 11, Gandhinagar",
        "landmark": "Near Old Sachivalaya",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "pincode": "380079",
        "rating": 4.8,
        "reviewCount": 164,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:31:25.324671+00:00",
            "freshnessScore": 96.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ahd-20",
        "name": "Tata Power - Mahatma Mandir Convention Centre",
        "operator": "Tata Power",
        "lat": 23.228,
        "lng": 72.662,
        "address": "Sector 13C, Gandhinagar",
        "landmark": "Convention Centre Gate 2",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "pincode": "380079",
        "rating": 4.5,
        "reviewCount": 79,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:16:25.324671+00:00",
            "freshnessScore": 84.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ahd-21",
        "name": "Jio-bp pulse - Kudasan Reliance Cross Road Hub",
        "operator": "Jio-bp pulse",
        "lat": 23.185,
        "lng": 72.628,
        "address": "Urjanagar, Kudasan, Gandhinagar",
        "landmark": "Reliance Cross Roads",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "pincode": "380049",
        "rating": 4.9,
        "reviewCount": 203,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:57:25.324671+00:00",
            "freshnessScore": 69.6,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ahd-22",
        "name": "Kazam - Naroda GIDC Industrial Hub",
        "operator": "Kazam",
        "lat": 23.078,
        "lng": 72.665,
        "address": "National Highway 8, Naroda GIDC",
        "landmark": "Near Galaxy Cinema",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "pincode": "380059",
        "rating": 4.5,
        "reviewCount": 198,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 30.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 16.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:19:25.324671+00:00",
            "freshnessScore": 87.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ahd-23",
        "name": "Zeon Charging - Sanand GIDC Auto Corridor Hub",
        "operator": "Zeon Charging",
        "lat": 22.985,
        "lng": 72.385,
        "address": "Sanand-Viramgam Highway, Tata Motors Gate",
        "landmark": "Sanand Fast Bay",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "pincode": "380031",
        "rating": 4.5,
        "reviewCount": 73,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:31:25.324671+00:00",
            "freshnessScore": 96.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ahd-24",
        "name": "Tata Power - Vatva GIDC Phase 4 Fast Stop",
        "operator": "Tata Power",
        "lat": 22.955,
        "lng": 72.628,
        "address": "Phase 4 Industrial Area, Vatva",
        "landmark": "Near Vatva Railway Overbridge",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "pincode": "380097",
        "rating": 4.8,
        "reviewCount": 211,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:30:25.324671+00:00",
            "freshnessScore": 96.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-ahd-25",
        "name": "Statiq - Sarkhej Rohtak Highway Hub",
        "operator": "Statiq",
        "lat": 22.988,
        "lng": 72.498,
        "address": "Sarkhej-Dholka Rd, Sarkhej",
        "landmark": "Near Sarkhej Roza",
        "city": "Ahmedabad",
        "state": "Gujarat",
        "pincode": "380019",
        "rating": 4.5,
        "reviewCount": 80,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:06:25.324671+00:00",
            "freshnessScore": 76.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-jai-01",
        "name": "Tata Power - C-Scheme Statue Circle Hub",
        "operator": "Tata Power",
        "lat": 26.908,
        "lng": 75.802,
        "address": "Statue Circle, Bhagwan Das Rd, C-Scheme",
        "landmark": "Near Birla Auditorium",
        "city": "Jaipur",
        "state": "Rajasthan",
        "pincode": "302023",
        "rating": 4.8,
        "reviewCount": 148,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:21:25.324671+00:00",
            "freshnessScore": 88.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-jai-02",
        "name": "Tata Power - MI Road Panch Batti Superhub",
        "operator": "Tata Power",
        "lat": 26.918,
        "lng": 75.812,
        "address": "Mirza Ismail Road, Panch Batti",
        "landmark": "Near Raj Mandir Cinema",
        "city": "Jaipur",
        "state": "Rajasthan",
        "pincode": "302038",
        "rating": 4.8,
        "reviewCount": 150,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 150.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:24:25.324671+00:00",
            "freshnessScore": 91.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-jai-03",
        "name": "Statiq - Malviya Nagar World Trade Park",
        "operator": "Statiq",
        "lat": 26.853,
        "lng": 75.805,
        "address": "JLN Marg, D-Block, Malviya Nagar",
        "landmark": "WTP North Block Basement",
        "city": "Jaipur",
        "state": "Rajasthan",
        "pincode": "302050",
        "rating": 4.5,
        "reviewCount": 34,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 2,
            "lastReportedAt": "2026-08-16T06:52:25.324671+00:00",
            "freshnessScore": 65.6,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-jai-04",
        "name": "ChargeZone - Malviya Nagar Gaurav Tower Hub",
        "operator": "ChargeZone",
        "lat": 26.851,
        "lng": 75.808,
        "address": "Gaurav Tower Marg, Malviya Nagar",
        "landmark": "GT Central Fast Bay",
        "city": "Jaipur",
        "state": "Rajasthan",
        "pincode": "302033",
        "rating": 4.6,
        "reviewCount": 82,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:32:25.324671+00:00",
            "freshnessScore": 97.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-jai-05",
        "name": "Tata Power - Vaishali Nagar Amrapali Circle",
        "operator": "Tata Power",
        "lat": 26.905,
        "lng": 75.745,
        "address": "Amrapali Marg, Vaishali Nagar",
        "landmark": "Near National Handloom",
        "city": "Jaipur",
        "state": "Rajasthan",
        "pincode": "302025",
        "rating": 4.8,
        "reviewCount": 175,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:10:25.324671+00:00",
            "freshnessScore": 80.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-jai-06",
        "name": "Ather Grid - Vaishali Nagar Queens Road Bay",
        "operator": "Ather Grid",
        "lat": 26.898,
        "lng": 75.752,
        "address": "Queens Road, Vaishali Nagar",
        "landmark": "Near Akshardham Temple",
        "city": "Jaipur",
        "state": "Rajasthan",
        "pincode": "302040",
        "rating": 4.9,
        "reviewCount": 94,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Ather Grid",
                "powerKw": 3.3,
                "totalCount": 4,
                "availableCount": 2,
                "pricePerKwh": 0.0,
                "pricePerMin": 1.0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:11:25.324671+00:00",
            "freshnessScore": 80.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-jai-07",
        "name": "Statiq - Mansarovar VT Road B2 Bypass",
        "operator": "Statiq",
        "lat": 26.855,
        "lng": 75.768,
        "address": "VT Road, Sector 7, Mansarovar",
        "landmark": "Near Mansarovar Metro",
        "city": "Jaipur",
        "state": "Rajasthan",
        "pincode": "302031",
        "rating": 4.7,
        "reviewCount": 174,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:20:25.324671+00:00",
            "freshnessScore": 88.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-jai-08",
        "name": "Kazam - Mansarovar Madhyam Marg Hub",
        "operator": "Kazam",
        "lat": 26.862,
        "lng": 75.761,
        "address": "Madhyam Marg, Mansarovar",
        "landmark": "Near Technology Park",
        "city": "Jaipur",
        "state": "Rajasthan",
        "pincode": "302014",
        "rating": 4.5,
        "reviewCount": 42,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 30.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 16.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:33:25.324671+00:00",
            "freshnessScore": 98.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-jai-09",
        "name": "Tata Power - Tonk Road Glass Factory Plaza",
        "operator": "Tata Power",
        "lat": 26.878,
        "lng": 75.795,
        "address": "Tonk Road, Barkat Nagar",
        "landmark": "Near Glass Factory Signal",
        "city": "Jaipur",
        "state": "Rajasthan",
        "pincode": "302081",
        "rating": 4.8,
        "reviewCount": 173,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:31:25.324671+00:00",
            "freshnessScore": 96.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-jai-10",
        "name": "Ather Grid - Raja Park LBS College Road",
        "operator": "Ather Grid",
        "lat": 26.895,
        "lng": 75.828,
        "address": "Tilak Nagar / Raja Park Main Rd",
        "landmark": "Near LBS College",
        "city": "Jaipur",
        "state": "Rajasthan",
        "pincode": "302029",
        "rating": 4.7,
        "reviewCount": 54,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Ather Grid",
                "powerKw": 3.3,
                "totalCount": 4,
                "availableCount": 2,
                "pricePerKwh": 0.0,
                "pricePerMin": 1.0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 2,
            "lastReportedAt": "2026-08-16T07:10:25.324671+00:00",
            "freshnessScore": 80.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-jai-11",
        "name": "Tata Power - Jaipur Intl Airport Sanganer T2",
        "operator": "Tata Power",
        "lat": 26.828,
        "lng": 75.805,
        "address": "Airport Road, Sanganer, Jaipur",
        "landmark": "Terminal 2 Arrival Parking",
        "city": "Jaipur",
        "state": "Rajasthan",
        "pincode": "302061",
        "rating": 4.8,
        "reviewCount": 108,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:59:25.324671+00:00",
            "freshnessScore": 71.2,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-jai-12",
        "name": "Tata Power - Amer Fort Tourist Gateway Hub",
        "operator": "Tata Power",
        "lat": 26.985,
        "lng": 75.851,
        "address": "Delhi-Jaipur Highway, Amer",
        "landmark": "Elephant Village Parking Lot",
        "city": "Jaipur",
        "state": "Rajasthan",
        "pincode": "302025",
        "rating": 4.6,
        "reviewCount": 189,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:15:25.324671+00:00",
            "freshnessScore": 84.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-jai-13",
        "name": "Zeon Charging - Sitapura RIICO Industrial Hub",
        "operator": "Zeon Charging",
        "lat": 26.778,
        "lng": 75.835,
        "address": "Tonk Road, Sitapura Industrial Area",
        "landmark": "Near JECC Convention Centre",
        "city": "Jaipur",
        "state": "Rajasthan",
        "pincode": "302044",
        "rating": 4.7,
        "reviewCount": 127,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:18:25.324671+00:00",
            "freshnessScore": 86.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-jai-14",
        "name": "ChargeZone - Civil Lines Ajmer Road Hub",
        "operator": "ChargeZone",
        "lat": 26.902,
        "lng": 75.782,
        "address": "Jacob Road, Civil Lines",
        "landmark": "Near Railway Officers Club",
        "city": "Jaipur",
        "state": "Rajasthan",
        "pincode": "302091",
        "rating": 4.5,
        "reviewCount": 180,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:57:25.324671+00:00",
            "freshnessScore": 69.6,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-jai-15",
        "name": "Statiq - Bani Park Collectorate Circle",
        "operator": "Statiq",
        "lat": 26.928,
        "lng": 75.791,
        "address": "Kanti Chandra Rd, Bani Park",
        "landmark": "Collectorate Ground Parking",
        "city": "Jaipur",
        "state": "Rajasthan",
        "pincode": "302013",
        "rating": 4.7,
        "reviewCount": 219,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:17:25.324671+00:00",
            "freshnessScore": 85.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-jai-16",
        "name": "Jio-bp pulse - Sodala Elevated Road Fast Bay",
        "operator": "Jio-bp pulse",
        "lat": 26.895,
        "lng": 75.772,
        "address": "Ajmer Road, Sodala",
        "landmark": "Near Sodala Metro Station",
        "city": "Jaipur",
        "state": "Rajasthan",
        "pincode": "302023",
        "rating": 4.6,
        "reviewCount": 61,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 2,
            "lastReportedAt": "2026-08-16T06:53:25.324671+00:00",
            "freshnessScore": 66.4,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-jai-17",
        "name": "Tata Power - Jagatpura Mahal Road Hub",
        "operator": "Tata Power",
        "lat": 26.825,
        "lng": 75.855,
        "address": "Mahal Road, Jagatpura",
        "landmark": "Near Bombay Hospital",
        "city": "Jaipur",
        "state": "Rajasthan",
        "pincode": "302022",
        "rating": 4.7,
        "reviewCount": 49,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 1,
            "lastReportedAt": "2026-08-16T07:27:25.324671+00:00",
            "freshnessScore": 93.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-jai-18",
        "name": "Zeon Charging - Kukas Delhi Highway NH48 Hub",
        "operator": "Zeon Charging",
        "lat": 27.051,
        "lng": 75.902,
        "address": "NH48 Delhi Highway, Kukas",
        "landmark": "Near Le Meridien Jaipur",
        "city": "Jaipur",
        "state": "Rajasthan",
        "pincode": "302041",
        "rating": 4.6,
        "reviewCount": 114,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:58:25.324671+00:00",
            "freshnessScore": 70.4,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-jai-19",
        "name": "Statiq - Ajmer Highway 200ft Bypass",
        "operator": "Statiq",
        "lat": 26.875,
        "lng": 75.725,
        "address": "Ajmer Expressway, Kamla Nehru Nagar",
        "landmark": "Heerapura Power Grid Bay",
        "city": "Jaipur",
        "state": "Rajasthan",
        "pincode": "302024",
        "rating": 4.9,
        "reviewCount": 46,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:06:25.324671+00:00",
            "freshnessScore": 76.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-jai-20",
        "name": "Kazam - Chomu Highway NH52 Fast Stop",
        "operator": "Kazam",
        "lat": 27.165,
        "lng": 75.722,
        "address": "Sikar Road, Chomu Bypass",
        "landmark": "Highway Food Court Stop",
        "city": "Jaipur",
        "state": "Rajasthan",
        "pincode": "302068",
        "rating": 4.9,
        "reviewCount": 114,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 30.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 16.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:30:25.324671+00:00",
            "freshnessScore": 96.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-koc-01",
        "name": "Tata Power - MG Road Maharaja's College Metro",
        "operator": "Tata Power",
        "lat": 9.968,
        "lng": 76.285,
        "address": "MG Road, Shenoys, Kochi",
        "landmark": "Maharaja's Metro Ground Lot",
        "city": "Kochi",
        "state": "Kerala",
        "pincode": "682055",
        "rating": 4.6,
        "reviewCount": 61,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:32:25.324671+00:00",
            "freshnessScore": 97.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-koc-02",
        "name": "Statiq - Marine Drive Rainbow Bridge Plaza",
        "operator": "Statiq",
        "lat": 9.979,
        "lng": 76.275,
        "address": "Shanmugham Road, Marine Drive",
        "landmark": "Marine Walkway Car Park",
        "city": "Kochi",
        "state": "Kerala",
        "pincode": "682052",
        "rating": 4.9,
        "reviewCount": 114,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:12:25.324671+00:00",
            "freshnessScore": 81.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-koc-03",
        "name": "Tata Power - Edappally Lulu International Mall",
        "operator": "Tata Power",
        "lat": 10.027,
        "lng": 76.308,
        "address": "NH 544, Edappally Junction",
        "landmark": "Lulu Mall Multi-Level P2",
        "city": "Kochi",
        "state": "Kerala",
        "pincode": "682071",
        "rating": 4.8,
        "reviewCount": 83,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:11:25.324671+00:00",
            "freshnessScore": 80.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-koc-04",
        "name": "ChargeZone - Edappally Toll Bypass Junction",
        "operator": "ChargeZone",
        "lat": 10.035,
        "lng": 76.312,
        "address": "Kochi Bypass, Edappally Toll",
        "landmark": "Near Oberon Mall",
        "city": "Kochi",
        "state": "Kerala",
        "pincode": "682062",
        "rating": 4.6,
        "reviewCount": 209,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:51:25.324671+00:00",
            "freshnessScore": 64.8,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-koc-05",
        "name": "Tata Power - Kakkanad Infopark Phase 1 Athani",
        "operator": "Tata Power",
        "lat": 10.012,
        "lng": 76.362,
        "address": "Infopark Expressway, Kakkanad",
        "landmark": "Athani Commercial Gate",
        "city": "Kochi",
        "state": "Kerala",
        "pincode": "682058",
        "rating": 4.6,
        "reviewCount": 223,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:52:25.324671+00:00",
            "freshnessScore": 65.6,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-koc-06",
        "name": "Statiq - Kakkanad Infopark Phase 2 SmartCity",
        "operator": "Statiq",
        "lat": 9.998,
        "lng": 76.375,
        "address": "SmartCity Kochi, Infopark Phase 2",
        "landmark": "SmartCity Pavilion 1",
        "city": "Kochi",
        "state": "Kerala",
        "pincode": "682067",
        "rating": 4.6,
        "reviewCount": 205,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:56:25.324671+00:00",
            "freshnessScore": 68.8,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-koc-07",
        "name": "BESCOM - Kakkanad Collectorate Junction",
        "operator": "BESCOM",
        "lat": 10.018,
        "lng": 76.348,
        "address": "Civil Station Road, Kakkanad",
        "landmark": "District Collectorate Parking",
        "city": "Kochi",
        "state": "Kerala",
        "pincode": "682074",
        "rating": 4.8,
        "reviewCount": 66,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 8.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:29:25.324671+00:00",
            "freshnessScore": 95.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-koc-08",
        "name": "Ather Grid - Fort Kochi Parade Ground Hub",
        "operator": "Ather Grid",
        "lat": 9.965,
        "lng": 76.242,
        "address": "Parade Road, Fort Kochi",
        "landmark": "Near St Francis Church",
        "city": "Kochi",
        "state": "Kerala",
        "pincode": "682072",
        "rating": 4.8,
        "reviewCount": 85,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Ather Grid",
                "powerKw": 3.3,
                "totalCount": 4,
                "availableCount": 3,
                "pricePerKwh": 0.0,
                "pricePerMin": 1.0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:32:25.324671+00:00",
            "freshnessScore": 97.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-koc-09",
        "name": "Tata Power - Vytilla Mobility Hub Superhub",
        "operator": "Tata Power",
        "lat": 9.968,
        "lng": 76.318,
        "address": "Kaniyampuzha Rd, Vytilla Mobility Hub",
        "landmark": "EV Bus Terminal Bay",
        "city": "Kochi",
        "state": "Kerala",
        "pincode": "682064",
        "rating": 4.7,
        "reviewCount": 229,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 150.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:11:25.324671+00:00",
            "freshnessScore": 80.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-koc-10",
        "name": "Jio-bp pulse - Palarivattom Bypass Junction",
        "operator": "Jio-bp pulse",
        "lat": 10.005,
        "lng": 76.31,
        "address": "Civil Line Rd, Palarivattom",
        "landmark": "Near Medical Centre",
        "city": "Kochi",
        "state": "Kerala",
        "pincode": "682069",
        "rating": 4.4,
        "reviewCount": 105,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:19:25.324671+00:00",
            "freshnessScore": 87.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-koc-11",
        "name": "Tata Power - Aluva Metro Terminal Fast Hub",
        "operator": "Tata Power",
        "lat": 10.108,
        "lng": 76.355,
        "address": "Aluva Bypass Road, Subhash Nagar",
        "landmark": "Aluva Metro Station Ground",
        "city": "Kochi",
        "state": "Kerala",
        "pincode": "682017",
        "rating": 4.6,
        "reviewCount": 46,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:09:25.324671+00:00",
            "freshnessScore": 79.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-koc-12",
        "name": "Tata Power - Cochin Intl Airport Nedumbassery T3",
        "operator": "Tata Power",
        "lat": 10.152,
        "lng": 76.392,
        "address": "CIAL Terminal 3, Nedumbassery",
        "landmark": "Canopy Car Parking Bay",
        "city": "Kochi",
        "state": "Kerala",
        "pincode": "682045",
        "rating": 4.5,
        "reviewCount": 114,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:25:25.324671+00:00",
            "freshnessScore": 92.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-koc-13",
        "name": "Statiq - Cochin Intl Airport Domestic T1",
        "operator": "Statiq",
        "lat": 10.155,
        "lng": 76.388,
        "address": "Terminal 1 Domestic, Nedumbassery",
        "landmark": "Domestic Arrival Lot",
        "city": "Kochi",
        "state": "Kerala",
        "pincode": "682093",
        "rating": 4.7,
        "reviewCount": 157,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:19:25.324671+00:00",
            "freshnessScore": 87.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-koc-14",
        "name": "Ather Grid - Panampilly Nagar Central Avenue",
        "operator": "Ather Grid",
        "lat": 9.958,
        "lng": 76.295,
        "address": "Panampilly Nagar Main Ave",
        "landmark": "Near Regional Passport Office",
        "city": "Kochi",
        "state": "Kerala",
        "pincode": "682066",
        "rating": 4.8,
        "reviewCount": 197,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Ather Grid",
                "powerKw": 3.3,
                "totalCount": 4,
                "availableCount": 3,
                "pricePerKwh": 0.0,
                "pricePerMin": 1.0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:22:25.324671+00:00",
            "freshnessScore": 89.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-koc-15",
        "name": "Kazam - Cherai Beach Road Tourist Stop",
        "operator": "Kazam",
        "lat": 10.138,
        "lng": 76.178,
        "address": "Munambam Road, Cherai Beach",
        "landmark": "Beachside Resort Lot",
        "city": "Kochi",
        "state": "Kerala",
        "pincode": "682043",
        "rating": 4.7,
        "reviewCount": 197,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 30.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 16.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:20:25.324671+00:00",
            "freshnessScore": 88.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-koc-16",
        "name": "ChargeZone - Kalamassery CUSAT Metro Hub",
        "operator": "ChargeZone",
        "lat": 10.045,
        "lng": 76.328,
        "address": "South Kalamassery, NH544",
        "landmark": "Near CUSAT Metro Gate",
        "city": "Kochi",
        "state": "Kerala",
        "pincode": "682082",
        "rating": 4.9,
        "reviewCount": 197,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:33:25.324671+00:00",
            "freshnessScore": 98.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-koc-17",
        "name": "Zeon Charging - Kundannoor Maradu Crowne Plaza",
        "operator": "Zeon Charging",
        "lat": 9.935,
        "lng": 76.321,
        "address": "NH66 Bypass, Kundannoor Junction",
        "landmark": "Near Crowne Plaza Kochi",
        "city": "Kochi",
        "state": "Kerala",
        "pincode": "682010",
        "rating": 4.6,
        "reviewCount": 215,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:19:25.324671+00:00",
            "freshnessScore": 87.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-koc-18",
        "name": "BESCOM - Tripunithura Statue Junction",
        "operator": "BESCOM",
        "lat": 9.951,
        "lng": 76.348,
        "address": "Hill Palace Road, Tripunithura",
        "landmark": "Near Statue Junction",
        "city": "Kochi",
        "state": "Kerala",
        "pincode": "682056",
        "rating": 4.5,
        "reviewCount": 207,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 8.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:50:25.324671+00:00",
            "freshnessScore": 64.0,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-koc-19",
        "name": "Zeon Charging - Angamaly National Highway NH544",
        "operator": "Zeon Charging",
        "lat": 10.195,
        "lng": 76.385,
        "address": "Salem-Kochi Highway, Angamaly",
        "landmark": "Highway Food Plaza",
        "city": "Kochi",
        "state": "Kerala",
        "pincode": "682040",
        "rating": 4.5,
        "reviewCount": 194,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:14:25.324671+00:00",
            "freshnessScore": 83.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-koc-20",
        "name": "Tata Power - Willingdon Island Port Trust",
        "operator": "Tata Power",
        "lat": 9.945,
        "lng": 76.268,
        "address": "Bristow Road, Willingdon Island",
        "landmark": "Cochin Port Trust Lot",
        "city": "Kochi",
        "state": "Kerala",
        "pincode": "682015",
        "rating": 4.8,
        "reviewCount": 38,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 1,
            "lastReportedAt": "2026-08-16T07:02:25.324671+00:00",
            "freshnessScore": 73.6,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-chd-01",
        "name": "Tata Power - Sector 17 Plaza Neelam Cinema",
        "operator": "Tata Power",
        "lat": 30.739,
        "lng": 76.782,
        "address": "Sector 17C, Central Plaza, Chandigarh",
        "landmark": "Behind Neelam Theatre",
        "city": "Chandigarh",
        "state": "Punjab",
        "pincode": "160068",
        "rating": 4.7,
        "reviewCount": 154,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:25:25.324671+00:00",
            "freshnessScore": 92.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-chd-02",
        "name": "ChargeZone - Sector 35 Hotel JW Marriott Hub",
        "operator": "ChargeZone",
        "lat": 30.722,
        "lng": 76.765,
        "address": "Dakshin Marg, Sector 35B, Chandigarh",
        "landmark": "JW Marriott Basement Lot",
        "city": "Chandigarh",
        "state": "Punjab",
        "pincode": "160087",
        "rating": 4.6,
        "reviewCount": 175,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:19:25.324671+00:00",
            "freshnessScore": 87.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-chd-03",
        "name": "Tata Power - Industrial Area Phase 1 Elante Mall",
        "operator": "Tata Power",
        "lat": 30.705,
        "lng": 76.801,
        "address": "178 Industrial Area Phase 1, Chandigarh",
        "landmark": "Elante Mall P2 Fast Bay",
        "city": "Chandigarh",
        "state": "Punjab",
        "pincode": "160010",
        "rating": 4.6,
        "reviewCount": 145,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:00:25.324671+00:00",
            "freshnessScore": 72.0,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-chd-04",
        "name": "Statiq - Industrial Area Phase 1 Hyatt Hub",
        "operator": "Statiq",
        "lat": 30.708,
        "lng": 76.804,
        "address": "Next to Elante Mall, Industrial Area 1",
        "landmark": "Hyatt Regency Open Lot",
        "city": "Chandigarh",
        "state": "Punjab",
        "pincode": "160027",
        "rating": 4.5,
        "reviewCount": 173,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:22:25.324671+00:00",
            "freshnessScore": 89.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-chd-05",
        "name": "Ather Grid - Sector 22 Aroma Chowk Hub",
        "operator": "Ather Grid",
        "lat": 30.731,
        "lng": 76.771,
        "address": "Himalaya Marg, Sector 22C",
        "landmark": "Near Hotel Aroma",
        "city": "Chandigarh",
        "state": "Punjab",
        "pincode": "160028",
        "rating": 4.9,
        "reviewCount": 34,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Ather Grid",
                "powerKw": 3.3,
                "totalCount": 4,
                "availableCount": 3,
                "pricePerKwh": 0.0,
                "pricePerMin": 1.0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:04:25.324671+00:00",
            "freshnessScore": 75.2,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-chd-06",
        "name": "Tata Power - Sector 43 ISBT Bus Terminal",
        "operator": "Tata Power",
        "lat": 30.718,
        "lng": 76.745,
        "address": "Inter State Bus Terminus, Sector 43",
        "landmark": "ISBT Multi-Level Parking",
        "city": "Chandigarh",
        "state": "Punjab",
        "pincode": "160055",
        "rating": 4.8,
        "reviewCount": 158,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:27:25.324671+00:00",
            "freshnessScore": 93.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-chd-07",
        "name": "Ather Grid - Sector 8 Inner Market Cafe Bay",
        "operator": "Ather Grid",
        "lat": 30.745,
        "lng": 76.792,
        "address": "Madhya Marg, Sector 8C",
        "landmark": "Near Sector 8 Market",
        "city": "Chandigarh",
        "state": "Punjab",
        "pincode": "160025",
        "rating": 4.7,
        "reviewCount": 239,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Ather Grid",
                "powerKw": 3.3,
                "totalCount": 4,
                "availableCount": 2,
                "pricePerKwh": 0.0,
                "pricePerMin": 1.0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:19:25.324671+00:00",
            "freshnessScore": 87.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-chd-08",
        "name": "Statiq - Sector 26 Madhya Marg Fast Bay",
        "operator": "Statiq",
        "lat": 30.725,
        "lng": 76.815,
        "address": "Madhya Marg, Sector 26 Grain Market",
        "landmark": "Near Grain Market Flyover",
        "city": "Chandigarh",
        "state": "Punjab",
        "pincode": "160059",
        "rating": 4.8,
        "reviewCount": 98,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:32:25.324671+00:00",
            "freshnessScore": 97.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-chd-09",
        "name": "BESCOM - Sector 9 UT Secretariat Hub",
        "operator": "BESCOM",
        "lat": 30.748,
        "lng": 76.785,
        "address": "Jan Marg, Sector 9D, Chandigarh",
        "landmark": "UT Secretariat Car Park",
        "city": "Chandigarh",
        "state": "Punjab",
        "pincode": "160048",
        "rating": 4.5,
        "reviewCount": 167,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 8.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:25:25.324671+00:00",
            "freshnessScore": 92.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-chd-10",
        "name": "Tata Power - Sukhna Lake Promenade Hub",
        "operator": "Tata Power",
        "lat": 30.742,
        "lng": 76.818,
        "address": "Uttar Marg, Sukhna Lake",
        "landmark": "Main Lake Car Parking",
        "city": "Chandigarh",
        "state": "Punjab",
        "pincode": "160091",
        "rating": 4.7,
        "reviewCount": 207,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:05:25.324671+00:00",
            "freshnessScore": 76.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-chd-11",
        "name": "Kazam - Panjab University Sector 14",
        "operator": "Kazam",
        "lat": 30.76,
        "lng": 76.768,
        "address": "PU South Campus, Sector 14",
        "landmark": "Student Centre Parking",
        "city": "Chandigarh",
        "state": "Punjab",
        "pincode": "160065",
        "rating": 4.5,
        "reviewCount": 150,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 30.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 16.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:56:25.324671+00:00",
            "freshnessScore": 68.8,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-chd-12",
        "name": "Tata Power - Mohali Phase 7 Commercial Hub",
        "operator": "Tata Power",
        "lat": 30.702,
        "lng": 76.715,
        "address": "Phase 7 Market, SAS Nagar, Mohali",
        "landmark": "Near Phase 7 Bus Stand",
        "city": "Chandigarh",
        "state": "Punjab",
        "pincode": "160084",
        "rating": 4.7,
        "reviewCount": 164,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 3,
            "lastReportedAt": "2026-08-16T06:51:25.324671+00:00",
            "freshnessScore": 64.8,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-chd-13",
        "name": "ChargeZone - Mohali Sector 82 IT City QuarkCity",
        "operator": "ChargeZone",
        "lat": 30.665,
        "lng": 76.748,
        "address": "IT City, Sector 82, Mohali",
        "landmark": "QuarkCity Commercial Tower",
        "city": "Chandigarh",
        "state": "Punjab",
        "pincode": "160076",
        "rating": 4.6,
        "reviewCount": 149,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:57:25.324671+00:00",
            "freshnessScore": 69.6,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-chd-14",
        "name": "Statiq - Mohali Phase 11 Stadium Plaza",
        "operator": "Statiq",
        "lat": 30.681,
        "lng": 76.735,
        "address": "Sector 65 / Phase 11, Mohali",
        "landmark": "Near PCA Cricket Stadium",
        "city": "Chandigarh",
        "state": "Punjab",
        "pincode": "160041",
        "rating": 4.5,
        "reviewCount": 148,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:18:25.324671+00:00",
            "freshnessScore": 86.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-chd-15",
        "name": "Tata Power - Mohali Bestech Square Mall",
        "operator": "Tata Power",
        "lat": 30.685,
        "lng": 76.728,
        "address": "Sector 66, SAS Nagar, Mohali",
        "landmark": "Bestech Mall Basement 1",
        "city": "Chandigarh",
        "state": "Punjab",
        "pincode": "160078",
        "rating": 4.4,
        "reviewCount": 38,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:13:25.324671+00:00",
            "freshnessScore": 82.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-chd-16",
        "name": "Tata Power - Chandigarh International Airport",
        "operator": "Tata Power",
        "lat": 30.672,
        "lng": 76.788,
        "address": "New Civil Air Terminal, Jheurheri",
        "landmark": "Airport MLCP Level 1",
        "city": "Chandigarh",
        "state": "Punjab",
        "pincode": "160041",
        "rating": 4.5,
        "reviewCount": 144,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:56:25.324671+00:00",
            "freshnessScore": 68.8,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-chd-17",
        "name": "Tata Power - Panchkula Sector 5 HUDA Ground",
        "operator": "Tata Power",
        "lat": 30.695,
        "lng": 76.855,
        "address": "Sector 5, City Centre, Panchkula",
        "landmark": "HUDA Ground Open Bay",
        "city": "Chandigarh",
        "state": "Punjab",
        "pincode": "160085",
        "rating": 4.5,
        "reviewCount": 148,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:24:25.324671+00:00",
            "freshnessScore": 91.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-chd-18",
        "name": "Statiq - Panchkula Sector 20 Market Hub",
        "operator": "Statiq",
        "lat": 30.678,
        "lng": 76.865,
        "address": "Sector 20 Main Market, Panchkula",
        "landmark": "Commercial Complex Lot",
        "city": "Chandigarh",
        "state": "Punjab",
        "pincode": "160066",
        "rating": 4.6,
        "reviewCount": 187,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:57:25.324671+00:00",
            "freshnessScore": 69.6,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-chd-19",
        "name": "ChargeZone - Panchkula IT Park MDC Sector 6",
        "operator": "ChargeZone",
        "lat": 30.718,
        "lng": 76.848,
        "address": "Mansa Devi Complex, Sector 6",
        "landmark": "IT Park Building 1",
        "city": "Chandigarh",
        "state": "Punjab",
        "pincode": "160054",
        "rating": 4.6,
        "reviewCount": 228,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:18:25.324671+00:00",
            "freshnessScore": 86.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-chd-20",
        "name": "Zeon Charging - Zirakpur VIP Road Highway Plaza",
        "operator": "Zeon Charging",
        "lat": 30.645,
        "lng": 76.821,
        "address": "Ambala-Chandigarh Highway, Zirakpur",
        "landmark": "Near Metro Cash & Carry",
        "city": "Chandigarh",
        "state": "Punjab",
        "pincode": "160061",
        "rating": 4.8,
        "reviewCount": 55,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:57:25.324671+00:00",
            "freshnessScore": 69.6,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-lko-01",
        "name": "Tata Power - Hazratganj Mayfair Building Hub",
        "operator": "Tata Power",
        "lat": 26.852,
        "lng": 80.945,
        "address": "MG Marg, Hazratganj, Lucknow",
        "landmark": "Opposite Mayfair Cinema",
        "city": "Lucknow",
        "state": "Uttar Pradesh",
        "pincode": "226032",
        "rating": 4.4,
        "reviewCount": 48,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:02:25.324671+00:00",
            "freshnessScore": 73.6,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-lko-02",
        "name": "Statiq - Gomti Nagar Vibhuti Khand Cyber",
        "operator": "Statiq",
        "lat": 26.865,
        "lng": 81.002,
        "address": "Vibhuti Khand, Gomti Nagar",
        "landmark": "Near Cyber Heights Tower",
        "city": "Lucknow",
        "state": "Uttar Pradesh",
        "pincode": "226040",
        "rating": 4.8,
        "reviewCount": 183,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 3,
            "lastReportedAt": "2026-08-16T07:31:25.324671+00:00",
            "freshnessScore": 96.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-lko-03",
        "name": "Tata Power - Gomti Nagar Riverside Mall Hub",
        "operator": "Tata Power",
        "lat": 26.858,
        "lng": 80.985,
        "address": "Vipin Khand, Gomti Nagar",
        "landmark": "Riverside Mall Basement B1",
        "city": "Lucknow",
        "state": "Uttar Pradesh",
        "pincode": "226081",
        "rating": 4.8,
        "reviewCount": 52,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:27:25.324671+00:00",
            "freshnessScore": 93.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-lko-04",
        "name": "Ather Grid - Gomti Nagar Patrakarpuram Plaza",
        "operator": "Ather Grid",
        "lat": 26.845,
        "lng": 80.998,
        "address": "Patrakarpuram Crossing, Gomti Nagar",
        "landmark": "Near SRS Cinemas",
        "city": "Lucknow",
        "state": "Uttar Pradesh",
        "pincode": "226032",
        "rating": 4.7,
        "reviewCount": 85,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Ather Grid",
                "powerKw": 3.3,
                "totalCount": 4,
                "availableCount": 3,
                "pricePerKwh": 0.0,
                "pricePerMin": 1.0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:59:25.324671+00:00",
            "freshnessScore": 71.2,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-lko-05",
        "name": "Tata Power - Shaheed Path Lulu Mall Superhub",
        "operator": "Tata Power",
        "lat": 26.785,
        "lng": 80.998,
        "address": "Amar Shaheed Path, Golf City, Sector B",
        "landmark": "Lulu Mall Ground Fast Bay",
        "city": "Lucknow",
        "state": "Uttar Pradesh",
        "pincode": "226088",
        "rating": 4.5,
        "reviewCount": 165,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 150.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:29:25.324671+00:00",
            "freshnessScore": 95.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-lko-06",
        "name": "Statiq - Shaheed Path Phoenix Palassio",
        "operator": "Statiq",
        "lat": 26.802,
        "lng": 81.011,
        "address": "Sector 7, Gomti Nagar Extension",
        "landmark": "Phoenix Palassio P2 Bay",
        "city": "Lucknow",
        "state": "Uttar Pradesh",
        "pincode": "226094",
        "rating": 4.4,
        "reviewCount": 120,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:07:25.324671+00:00",
            "freshnessScore": 77.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-lko-07",
        "name": "ChargeZone - Ekana Cricket Stadium Complex",
        "operator": "ChargeZone",
        "lat": 26.798,
        "lng": 81.015,
        "address": "Shaheed Path, Sultanpur Road",
        "landmark": "Ekana Sports City Parking",
        "city": "Lucknow",
        "state": "Uttar Pradesh",
        "pincode": "226051",
        "rating": 4.5,
        "reviewCount": 194,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:12:25.324671+00:00",
            "freshnessScore": 81.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-lko-08",
        "name": "Tata Power - Alambagh Metro Station Hub",
        "operator": "Tata Power",
        "lat": 26.818,
        "lng": 80.908,
        "address": "Kanpur Road, Alambagh",
        "landmark": "Alambagh Bus Terminal Lot",
        "city": "Lucknow",
        "state": "Uttar Pradesh",
        "pincode": "226091",
        "rating": 4.5,
        "reviewCount": 236,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:05:25.324671+00:00",
            "freshnessScore": 76.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-lko-09",
        "name": "Tata Power - CCS Intl Airport Amausi Terminal",
        "operator": "Tata Power",
        "lat": 26.762,
        "lng": 80.885,
        "address": "Chaudhary Charan Singh Airport, Amausi",
        "landmark": "T2 Domestic Arrival Lot",
        "city": "Lucknow",
        "state": "Uttar Pradesh",
        "pincode": "226068",
        "rating": 4.8,
        "reviewCount": 48,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:17:25.324671+00:00",
            "freshnessScore": 85.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-lko-10",
        "name": "BESCOM - Indira Nagar Munshipulia Metro",
        "operator": "BESCOM",
        "lat": 26.885,
        "lng": 80.988,
        "address": "Munshipulia Crossing, Indira Nagar",
        "landmark": "Metro Station Ground Lot",
        "city": "Lucknow",
        "state": "Uttar Pradesh",
        "pincode": "226082",
        "rating": 4.6,
        "reviewCount": 101,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 8.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:51:25.324671+00:00",
            "freshnessScore": 64.8,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-lko-11",
        "name": "Ather Grid - Mahanagar Gole Market Hub",
        "operator": "Ather Grid",
        "lat": 26.878,
        "lng": 80.958,
        "address": "Mandir Marg, Gole Market, Mahanagar",
        "landmark": "Commercial Plaza Ground",
        "city": "Lucknow",
        "state": "Uttar Pradesh",
        "pincode": "226023",
        "rating": 4.5,
        "reviewCount": 90,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Ather Grid",
                "powerKw": 3.3,
                "totalCount": 4,
                "availableCount": 2,
                "pricePerKwh": 0.0,
                "pricePerMin": 1.0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:26:25.324671+00:00",
            "freshnessScore": 92.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-lko-12",
        "name": "Kazam - Aliganj Kapoorthala Shopping Hub",
        "operator": "Kazam",
        "lat": 26.888,
        "lng": 80.942,
        "address": "Kapoorthala Road, Sector A, Aliganj",
        "landmark": "Near Post Office",
        "city": "Lucknow",
        "state": "Uttar Pradesh",
        "pincode": "226032",
        "rating": 4.8,
        "reviewCount": 190,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 30.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 16.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:04:25.324671+00:00",
            "freshnessScore": 75.2,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-lko-13",
        "name": "Tata Power - Charbagh Railway Station Plaza",
        "operator": "Tata Power",
        "lat": 26.832,
        "lng": 80.922,
        "address": "Station Road, Charbagh",
        "landmark": "Railway Circulating Area",
        "city": "Lucknow",
        "state": "Uttar Pradesh",
        "pincode": "226062",
        "rating": 4.7,
        "reviewCount": 236,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:52:25.324671+00:00",
            "freshnessScore": 65.6,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-lko-14",
        "name": "Statiq - Jankipuram Engineering College Hub",
        "operator": "Statiq",
        "lat": 26.915,
        "lng": 80.948,
        "address": "Sitapur Road, Jankipuram",
        "landmark": "Near IET Lucknow",
        "city": "Lucknow",
        "state": "Uttar Pradesh",
        "pincode": "226054",
        "rating": 4.9,
        "reviewCount": 189,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:02:25.324671+00:00",
            "freshnessScore": 73.6,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-lko-15",
        "name": "Jio-bp pulse - Vrindavan Yojana Raebareli Rd",
        "operator": "Jio-bp pulse",
        "lat": 26.765,
        "lng": 80.945,
        "address": "Raebareli Road, Vrindavan Colony",
        "landmark": "Near SGPGI Gate",
        "city": "Lucknow",
        "state": "Uttar Pradesh",
        "pincode": "226047",
        "rating": 4.8,
        "reviewCount": 232,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:00:25.324671+00:00",
            "freshnessScore": 72.0,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-lko-16",
        "name": "Statiq - Faizabad Road Crown Mall Fast Bay",
        "operator": "Statiq",
        "lat": 26.888,
        "lng": 81.045,
        "address": "Ayodhya Highway, Tiwari Ganj",
        "landmark": "Crown Mall Basement",
        "city": "Lucknow",
        "state": "Uttar Pradesh",
        "pincode": "226039",
        "rating": 4.8,
        "reviewCount": 70,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:20:25.324671+00:00",
            "freshnessScore": 88.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-lko-17",
        "name": "Zeon Charging - Transport Nagar Kanpur Road Hub",
        "operator": "Zeon Charging",
        "lat": 26.778,
        "lng": 80.875,
        "address": "Kanpur - Lucknow Highway, TP Nagar",
        "landmark": "Near RTO Office",
        "city": "Lucknow",
        "state": "Uttar Pradesh",
        "pincode": "226088",
        "rating": 4.6,
        "reviewCount": 104,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:31:25.324671+00:00",
            "freshnessScore": 96.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-lko-18",
        "name": "Kazam - Ashiyana Bangla Bazar Plaza",
        "operator": "Kazam",
        "lat": 26.798,
        "lng": 80.918,
        "address": "Kanpur Road Scheme, Ashiyana",
        "landmark": "Near Smriti Upvan",
        "city": "Lucknow",
        "state": "Uttar Pradesh",
        "pincode": "226033",
        "rating": 4.6,
        "reviewCount": 33,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 30.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 16.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:14:25.324671+00:00",
            "freshnessScore": 83.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-lko-19",
        "name": "BESCOM - Chowk Medical College Gateway",
        "operator": "BESCOM",
        "lat": 26.868,
        "lng": 80.915,
        "address": "Shah Mina Road, Chowk",
        "landmark": "Near KGMU Trauma Centre",
        "city": "Lucknow",
        "state": "Uttar Pradesh",
        "pincode": "226089",
        "rating": 4.7,
        "reviewCount": 107,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 8.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:52:25.324671+00:00",
            "freshnessScore": 65.6,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-lko-20",
        "name": "Zeon Charging - BBD University Lucknow-Ayodhya NH",
        "operator": "Zeon Charging",
        "lat": 26.892,
        "lng": 81.072,
        "address": "Ayodhya Road, BBD Green City",
        "landmark": "Near BBD Campus Gate",
        "city": "Lucknow",
        "state": "Uttar Pradesh",
        "pincode": "226061",
        "rating": 4.8,
        "reviewCount": 73,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:21:25.324671+00:00",
            "freshnessScore": 88.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-goa-01",
        "name": "Tata Power - Panjim Patto Plaza EDC Complex",
        "operator": "Tata Power",
        "lat": 15.498,
        "lng": 73.838,
        "address": "Patto Centre, EDC Complex, Panaji",
        "landmark": "Near KTC Bus Stand",
        "city": "Goa",
        "state": "Goa",
        "pincode": "403029",
        "rating": 4.8,
        "reviewCount": 147,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:33:25.324671+00:00",
            "freshnessScore": 98.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-goa-02",
        "name": "Ather Grid - Panjim Miramar Beach Promenade",
        "operator": "Ather Grid",
        "lat": 15.485,
        "lng": 73.812,
        "address": "Dayanand Bandodkar Marg, Miramar",
        "landmark": "Near Miramar Beach Circle",
        "city": "Goa",
        "state": "Goa",
        "pincode": "403057",
        "rating": 4.7,
        "reviewCount": 220,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Ather Grid",
                "powerKw": 3.3,
                "totalCount": 4,
                "availableCount": 3,
                "pricePerKwh": 0.0,
                "pricePerMin": 1.0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 2,
            "lastReportedAt": "2026-08-16T06:59:25.324671+00:00",
            "freshnessScore": 71.2,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-goa-03",
        "name": "Tata Power - Porvorim Mall de Goa Superhub",
        "operator": "Tata Power",
        "lat": 15.528,
        "lng": 73.828,
        "address": "NH66, Porvorim, North Goa",
        "landmark": "Mall de Goa Basement 1",
        "city": "Goa",
        "state": "Goa",
        "pincode": "403069",
        "rating": 4.6,
        "reviewCount": 146,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 150.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:00:25.324671+00:00",
            "freshnessScore": 72.0,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-goa-04",
        "name": "Statiq - Candolim Fort Aguada Road Hub",
        "operator": "Statiq",
        "lat": 15.518,
        "lng": 73.768,
        "address": "Aguada-Siolim Road, Candolim",
        "landmark": "Near Taj Holiday Village",
        "city": "Goa",
        "state": "Goa",
        "pincode": "403072",
        "rating": 4.9,
        "reviewCount": 214,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 3,
            "lastReportedAt": "2026-08-16T07:29:25.324671+00:00",
            "freshnessScore": 95.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-goa-05",
        "name": "Ather Grid - Calangute Tito's Lane Junction",
        "operator": "Ather Grid",
        "lat": 15.542,
        "lng": 73.758,
        "address": "Calangute-Baga Road, Khobra Waddo",
        "landmark": "Near Tito's Lane Entry",
        "city": "Goa",
        "state": "Goa",
        "pincode": "403019",
        "rating": 4.7,
        "reviewCount": 55,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Ather Grid",
                "powerKw": 3.3,
                "totalCount": 4,
                "availableCount": 2,
                "pricePerKwh": 0.0,
                "pricePerMin": 1.0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:03:25.324671+00:00",
            "freshnessScore": 74.4,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-goa-06",
        "name": "Kazam - Baga Beach Creek Fast Stop",
        "operator": "Kazam",
        "lat": 15.555,
        "lng": 73.752,
        "address": "Baga Creek Road, Arpora",
        "landmark": "Near Baga Bridge",
        "city": "Goa",
        "state": "Goa",
        "pincode": "403014",
        "rating": 4.6,
        "reviewCount": 169,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 30.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 16.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:02:25.324671+00:00",
            "freshnessScore": 73.6,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-goa-07",
        "name": "Statiq - Anjuna Flea Market Coastal Hub",
        "operator": "Statiq",
        "lat": 15.578,
        "lng": 73.742,
        "address": "Monterio Vaddo, Anjuna",
        "landmark": "Near Curlies Beach Shack",
        "city": "Goa",
        "state": "Goa",
        "pincode": "403076",
        "rating": 4.4,
        "reviewCount": 88,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:54:25.324671+00:00",
            "freshnessScore": 67.19999999999999,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-goa-08",
        "name": "ChargeZone - Vagator Ozran Beach Fast Stop",
        "operator": "ChargeZone",
        "lat": 15.598,
        "lng": 73.745,
        "address": "Ozran Beach Road, Vagator",
        "landmark": "Near HillTop Goa",
        "city": "Goa",
        "state": "Goa",
        "pincode": "403024",
        "rating": 4.8,
        "reviewCount": 28,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:22:25.324671+00:00",
            "freshnessScore": 89.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-goa-09",
        "name": "Tata Power - Mapusa Gandhi Chowk Plaza",
        "operator": "Tata Power",
        "lat": 15.592,
        "lng": 73.815,
        "address": "Market Road, Mapusa, North Goa",
        "landmark": "Municipal Market Parking",
        "city": "Goa",
        "state": "Goa",
        "pincode": "403068",
        "rating": 4.7,
        "reviewCount": 46,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:59:25.324671+00:00",
            "freshnessScore": 71.2,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-goa-10",
        "name": "Jio-bp pulse - Siolim Chapora River Bridge",
        "operator": "Jio-bp pulse",
        "lat": 15.625,
        "lng": 73.768,
        "address": "Siolim-Morjim Road, Siolim",
        "landmark": "Near Chapora River Bridge",
        "city": "Goa",
        "state": "Goa",
        "pincode": "403066",
        "rating": 4.6,
        "reviewCount": 121,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:26:25.324671+00:00",
            "freshnessScore": 92.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-goa-11",
        "name": "Tata Power - Mopa Manohar Intl Airport T1",
        "operator": "Tata Power",
        "lat": 15.768,
        "lng": 73.865,
        "address": "Greenfield Intl Airport, Mopa, Pernem",
        "landmark": "MLCP Level 1 EV Superhub",
        "city": "Goa",
        "state": "Goa",
        "pincode": "403058",
        "rating": 4.9,
        "reviewCount": 159,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:29:25.324671+00:00",
            "freshnessScore": 95.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-goa-12",
        "name": "Tata Power - Margao Municipal Garden Hub",
        "operator": "Tata Power",
        "lat": 15.275,
        "lng": 73.958,
        "address": "Luis Miranda Road, Margao",
        "landmark": "Near Municipal Garden",
        "city": "Goa",
        "state": "Goa",
        "pincode": "403018",
        "rating": 4.7,
        "reviewCount": 193,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:22:25.324671+00:00",
            "freshnessScore": 89.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-goa-13",
        "name": "BESCOM - Margao KTC Bus Stand Plaza",
        "operator": "BESCOM",
        "lat": 15.285,
        "lng": 73.968,
        "address": "Pajifond, Margao, South Goa",
        "landmark": "KTC Bus Stand Parking",
        "city": "Goa",
        "state": "Goa",
        "pincode": "403062",
        "rating": 4.5,
        "reviewCount": 107,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 10.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "15A Socket",
                "powerKw": 3.3,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 8.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:16:25.324671+00:00",
            "freshnessScore": 84.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-goa-14",
        "name": "Statiq - Colva Beach Resort Fast Bay",
        "operator": "Statiq",
        "lat": 15.278,
        "lng": 73.918,
        "address": "Colva Beach Road, Salcete",
        "landmark": "Near Colva Circle",
        "city": "Goa",
        "state": "Goa",
        "pincode": "403090",
        "rating": 4.7,
        "reviewCount": 157,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:30:25.324671+00:00",
            "freshnessScore": 96.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-goa-15",
        "name": "Kazam - Benaulim Main Road Beach Stop",
        "operator": "Kazam",
        "lat": 15.258,
        "lng": 73.928,
        "address": "Maria Hall Junction, Benaulim",
        "landmark": "Near Joecons Resort",
        "city": "Goa",
        "state": "Goa",
        "pincode": "403033",
        "rating": 4.7,
        "reviewCount": 233,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 30.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 16.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:14:25.324671+00:00",
            "freshnessScore": 83.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-goa-16",
        "name": "Tata Power - Vasco da Gama Port Trust Hub",
        "operator": "Tata Power",
        "lat": 15.398,
        "lng": 73.812,
        "address": "Swatantra Path, Vasco da Gama",
        "landmark": "Near Vasco Railway Station",
        "city": "Goa",
        "state": "Goa",
        "pincode": "403076",
        "rating": 4.7,
        "reviewCount": 134,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:06:25.324671+00:00",
            "freshnessScore": 76.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-goa-17",
        "name": "Tata Power - Dabolim International Airport",
        "operator": "Tata Power",
        "lat": 15.381,
        "lng": 73.832,
        "address": "Airport Road, Dabolim, Goa",
        "landmark": "Arrival Terminal Parking Lot",
        "city": "Goa",
        "state": "Goa",
        "pincode": "403028",
        "rating": 4.8,
        "reviewCount": 192,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:26:25.324671+00:00",
            "freshnessScore": 92.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-goa-18",
        "name": "Zeon Charging - Majorda Highway Junction Stop",
        "operator": "Zeon Charging",
        "lat": 15.312,
        "lng": 73.925,
        "address": "Utorda-Majorda Road, Salcete",
        "landmark": "Near Majorda Railway Gate",
        "city": "Goa",
        "state": "Goa",
        "pincode": "403058",
        "rating": 4.5,
        "reviewCount": 189,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:57:25.324671+00:00",
            "freshnessScore": 69.6,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-goa-19",
        "name": "Tata Power - Old Goa Heritage Basilica Hub",
        "operator": "Tata Power",
        "lat": 15.502,
        "lng": 73.912,
        "address": "Bambolim-Old Goa Bypass",
        "landmark": "Near Bom Jesus Basilica",
        "city": "Goa",
        "state": "Goa",
        "pincode": "403099",
        "rating": 4.6,
        "reviewCount": 75,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 2,
            "lastReportedAt": "2026-08-16T07:26:25.324671+00:00",
            "freshnessScore": 92.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-goa-20",
        "name": "Statiq - Canacona Palolem Beach Stop",
        "operator": "Statiq",
        "lat": 15.012,
        "lng": 74.025,
        "address": "Palolem Down Street, Canacona",
        "landmark": "Near Palolem Beach Entry",
        "city": "Goa",
        "state": "Goa",
        "pincode": "403046",
        "rating": 4.6,
        "reviewCount": 213,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 3,
            "lastReportedAt": "2026-08-16T07:05:25.324671+00:00",
            "freshnessScore": 76.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-01",
        "name": "Zeon Charging - Zeon Fast Charger - Highway Grand Ramanagara",
        "operator": "Zeon Charging",
        "lat": 12.7209,
        "lng": 77.2798,
        "address": "Bengaluru-Mysuru Expressway NH275, KM 48",
        "landmark": "Adjacent to Highway Grand Dhaba & Starbucks",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571561",
        "rating": 4.6,
        "reviewCount": 31,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:14:25.324671+00:00",
            "freshnessScore": 83.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-02",
        "name": "Statiq Ultra-Fast - Maddur Tiffany's Plaza",
        "operator": "Statiq",
        "lat": 12.5841,
        "lng": 77.045,
        "address": "NH275 Expressway Rest Area, Maddur",
        "landmark": "Maddur Tiffany's Food Court",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571589",
        "rating": 4.5,
        "reviewCount": 76,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 120.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:14:25.324671+00:00",
            "freshnessScore": 83.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-03",
        "name": "Tata Power EZ Charge - Mandya Amaravathi Stop",
        "operator": "Tata Power",
        "lat": 12.525,
        "lng": 76.898,
        "address": "Bengaluru-Mysuru Expressway, Mandya",
        "landmark": "Near Amaravathi Hotel",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571578",
        "rating": 4.8,
        "reviewCount": 124,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:13:25.324671+00:00",
            "freshnessScore": 82.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-04",
        "name": "Jio-bp pulse - Srirangapatna Highway Express",
        "operator": "Jio-bp pulse",
        "lat": 12.418,
        "lng": 76.685,
        "address": "NH275 Expressway Terminal, Srirangapatna",
        "landmark": "Opposite Ranganathaswamy Temple Toll",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571554",
        "rating": 4.5,
        "reviewCount": 178,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:23:25.324671+00:00",
            "freshnessScore": 90.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-05",
        "name": "Tata Power Superhub - Khalapur Food Mall (Mum-Pune)",
        "operator": "Tata Power",
        "lat": 18.785,
        "lng": 73.285,
        "address": "Mumbai-Pune Expressway, Khalapur Toll (Pune side)",
        "landmark": "Khalapur Food Mall Court A",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571584",
        "rating": 4.5,
        "reviewCount": 98,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "Food Court",
            "24/7 Washroom",
            "EV Lounge",
            "Mall Parking",
            "Cinema",
            "WiFi",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 150.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:27:25.324671+00:00",
            "freshnessScore": 93.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-06",
        "name": "Statiq EV Hub - Urse Food Plaza (Pune-Mum)",
        "operator": "Statiq",
        "lat": 18.725,
        "lng": 73.655,
        "address": "Mumbai-Pune Expressway, Urse Toll (Mumbai side)",
        "landmark": "Urse Food Plaza Level 1",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571589",
        "rating": 4.5,
        "reviewCount": 71,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:53:25.324671+00:00",
            "freshnessScore": 66.4,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-07",
        "name": "ChargeZone Ultra-Fast - Talegaon Expressway Hub",
        "operator": "ChargeZone",
        "lat": 18.745,
        "lng": 73.695,
        "address": "Talegaon Toll Plaza, Mumbai-Pune Expressway",
        "landmark": "Talegaon Express Court",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571534",
        "rating": 4.7,
        "reviewCount": 82,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 120.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:24:25.324671+00:00",
            "freshnessScore": 91.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-08",
        "name": "Zeon Charging - Zeon Fast Charger - Lonavala Valvan Hub",
        "operator": "Zeon Charging",
        "lat": 18.758,
        "lng": 73.418,
        "address": "Old Mumbai-Pune Highway / Expressway Exit, Lonavala",
        "landmark": "Valvan Dam Food Plaza",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571580",
        "rating": 4.8,
        "reviewCount": 27,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:08:25.324671+00:00",
            "freshnessScore": 78.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-09",
        "name": "Statiq Superhub - Jewar Toll Rest Stop (Yamuna Expwy)",
        "operator": "Statiq",
        "lat": 28.145,
        "lng": 77.558,
        "address": "Yamuna Expressway KM 38, Jewar Plaza",
        "landmark": "Jewar Toll Fast Food Court",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571525",
        "rating": 4.9,
        "reviewCount": 231,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 120.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:10:25.324671+00:00",
            "freshnessScore": 80.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-10",
        "name": "Tata Power - Tappal Interchange Plaza (Yamuna Expwy)",
        "operator": "Tata Power",
        "lat": 27.955,
        "lng": 77.625,
        "address": "Yamuna Expressway KM 65, Tappal Interchange",
        "landmark": "Tappal Rest Stop",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571534",
        "rating": 4.6,
        "reviewCount": 237,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:56:25.324671+00:00",
            "freshnessScore": 68.8,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-11",
        "name": "ChargeZone - Mathura Milestone 105 Food Court",
        "operator": "ChargeZone",
        "lat": 27.585,
        "lng": 77.745,
        "address": "Yamuna Expressway KM 105, Mathura Milestone",
        "landmark": "Mathura Highway Oasis",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571592",
        "rating": 4.6,
        "reviewCount": 238,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:25:25.324671+00:00",
            "freshnessScore": 92.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-12",
        "name": "Zeon Charging - Zeon Fast Hub - Agra Ring Road Expressway Terminal",
        "operator": "Zeon Charging",
        "lat": 27.218,
        "lng": 78.085,
        "address": "Inner Ring Road Expressway Exit, Agra",
        "landmark": "Agra Highway Gateway",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571551",
        "rating": 4.9,
        "reviewCount": 69,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 1,
            "lastReportedAt": "2026-08-16T07:15:25.324671+00:00",
            "freshnessScore": 84.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-13",
        "name": "Statiq Superhub - Neemrana Highway Zone (NH48)",
        "operator": "Statiq",
        "lat": 27.988,
        "lng": 76.385,
        "address": "Delhi-Jaipur Highway NH48, Neemrana Japanese Zone",
        "landmark": "Near Hotel Ramada Neemrana",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571556",
        "rating": 4.5,
        "reviewCount": 127,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 120.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:21:25.324671+00:00",
            "freshnessScore": 88.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-14",
        "name": "Tata Power - Behror Midway Tourist Complex (NH48)",
        "operator": "Tata Power",
        "lat": 27.885,
        "lng": 76.285,
        "address": "Delhi-Jaipur Highway NH48, Behror",
        "landmark": "RTDC Midway Behror",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571593",
        "rating": 4.5,
        "reviewCount": 189,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 2,
            "lastReportedAt": "2026-08-16T07:04:25.324671+00:00",
            "freshnessScore": 75.2,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-15",
        "name": "Jio-bp pulse - Kotputli Highway Feast Plaza",
        "operator": "Jio-bp pulse",
        "lat": 27.708,
        "lng": 76.202,
        "address": "Delhi-Jaipur Highway NH48, Kotputli Bypass",
        "landmark": "Highway King Kotputli",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571518",
        "rating": 4.5,
        "reviewCount": 209,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:14:25.324671+00:00",
            "freshnessScore": 83.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-16",
        "name": "ChargeZone - Shahpura Highway Oasis (NH48)",
        "operator": "ChargeZone",
        "lat": 27.385,
        "lng": 75.955,
        "address": "Delhi-Jaipur Highway NH48, Shahpura",
        "landmark": "Near Shahpura Haveli",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571580",
        "rating": 4.7,
        "reviewCount": 82,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:55:25.324671+00:00",
            "freshnessScore": 68.0,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-17",
        "name": "Zeon Charging - Zeon Fast Charger - Hosur SIPCOT Highway Stop (NH48)",
        "operator": "Zeon Charging",
        "lat": 12.745,
        "lng": 77.825,
        "address": "Bengaluru-Chennai Highway NH48, Hosur",
        "landmark": "Near Sipcot Phase 1 Gate",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571598",
        "rating": 4.7,
        "reviewCount": 65,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:09:25.324671+00:00",
            "freshnessScore": 79.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-18",
        "name": "Tata Power - Krishnagiri Toll Plaza Hub (NH48)",
        "operator": "Tata Power",
        "lat": 12.518,
        "lng": 78.218,
        "address": "Bengaluru-Chennai Highway NH48, Krishnagiri Toll",
        "landmark": "A2B Food Plaza Krishnagiri",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571566",
        "rating": 4.8,
        "reviewCount": 226,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:51:25.324671+00:00",
            "freshnessScore": 64.8,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-19",
        "name": "Statiq - Vaniyambadi Highway Rest Stop (NH48)",
        "operator": "Statiq",
        "lat": 12.685,
        "lng": 78.618,
        "address": "Bengaluru-Chennai Highway NH48, Vaniyambadi",
        "landmark": "Highway Grand Food Court",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571597",
        "rating": 4.6,
        "reviewCount": 97,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:33:25.324671+00:00",
            "freshnessScore": 98.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-20",
        "name": "ChargeZone - Ambur Star Highway Hub (NH48)",
        "operator": "ChargeZone",
        "lat": 12.785,
        "lng": 78.715,
        "address": "Bengaluru-Chennai Highway NH48, Ambur Bypass",
        "landmark": "Near Star Biryani Highway Stop",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571520",
        "rating": 4.7,
        "reviewCount": 44,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:14:25.324671+00:00",
            "freshnessScore": 83.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-21",
        "name": "Tata Power - Vellore Golden Temple Express (NH48)",
        "operator": "Tata Power",
        "lat": 12.918,
        "lng": 79.135,
        "address": "Bengaluru-Chennai Highway NH48, Vellore",
        "landmark": "Near Sripuram Golden Temple Exit",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571560",
        "rating": 4.5,
        "reviewCount": 186,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:22:25.324671+00:00",
            "freshnessScore": 89.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-22",
        "name": "Zeon Charging - Zeon Fast Hub - Kanchipuram Highway Plaza (NH48)",
        "operator": "Zeon Charging",
        "lat": 12.835,
        "lng": 79.705,
        "address": "Bengaluru-Chennai Highway NH48, Kanchipuram Bypass",
        "landmark": "A2B Highway Plaza Kanchipuram",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571512",
        "rating": 4.7,
        "reviewCount": 218,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:33:25.324671+00:00",
            "freshnessScore": 98.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-23",
        "name": "Tata Power - Manor Fast Stop (Mumbai-Ahmedabad NH48)",
        "operator": "Tata Power",
        "lat": 19.745,
        "lng": 72.918,
        "address": "Mumbai-Ahmedabad Highway NH48, Manor",
        "landmark": "Manor Toll Rest Stop",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571550",
        "rating": 4.5,
        "reviewCount": 112,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:29:25.324671+00:00",
            "freshnessScore": 95.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-24",
        "name": "Statiq - Charoti Highway Dhaba (NH48)",
        "operator": "Statiq",
        "lat": 19.985,
        "lng": 72.885,
        "address": "Mumbai-Ahmedabad Highway NH48, Charoti Naka",
        "landmark": "Mahalaxmi Food Plaza",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571543",
        "rating": 4.5,
        "reviewCount": 187,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:02:25.324671+00:00",
            "freshnessScore": 73.6,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-25",
        "name": "Jio-bp pulse - Vapi GIDC Highway Plaza (NH48)",
        "operator": "Jio-bp pulse",
        "lat": 20.372,
        "lng": 72.918,
        "address": "Mumbai-Ahmedabad Highway NH48, Vapi",
        "landmark": "Near Vapi Toll Plaza",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571595",
        "rating": 4.5,
        "reviewCount": 202,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Type2",
                "powerKw": 7.4,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:27:25.324671+00:00",
            "freshnessScore": 93.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-26",
        "name": "ChargeZone - Navsari Highway Express (NH48)",
        "operator": "ChargeZone",
        "lat": 20.945,
        "lng": 72.935,
        "address": "Mumbai-Ahmedabad Highway NH48, Navsari",
        "landmark": "Sugar Bowl Rest Stop",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571517",
        "rating": 4.9,
        "reviewCount": 173,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:06:25.324671+00:00",
            "freshnessScore": 76.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-27",
        "name": "Tata Power - Surat Kamrej Toll Hub (NH48)",
        "operator": "Tata Power",
        "lat": 21.268,
        "lng": 72.965,
        "address": "Mumbai-Ahmedabad Highway NH48, Kamrej Toll",
        "landmark": "Kamrej Highway Plaza",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571537",
        "rating": 4.5,
        "reviewCount": 201,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:18:25.324671+00:00",
            "freshnessScore": 86.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-28",
        "name": "Zeon Charging - Zeon Ultra-Fast - Bharuch Narmada Bridge Plaza (NH48)",
        "operator": "Zeon Charging",
        "lat": 21.705,
        "lng": 73.018,
        "address": "Mumbai-Ahmedabad Highway NH48, Bharuch",
        "landmark": "Narmada Riverfront Highway Hub",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571565",
        "rating": 4.5,
        "reviewCount": 105,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 120.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 2,
            "lastReportedAt": "2026-08-16T07:16:25.324671+00:00",
            "freshnessScore": 84.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-29",
        "name": "Statiq - Vadodara Expressway Terminal (NE1)",
        "operator": "Statiq",
        "lat": 22.318,
        "lng": 73.185,
        "address": "Ahmedabad-Vadodara Expressway NE1 Exit, Vadodara",
        "landmark": "Golden Chowkdi Terminal",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571574",
        "rating": 4.4,
        "reviewCount": 177,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 3,
            "lastReportedAt": "2026-08-16T07:15:25.324671+00:00",
            "freshnessScore": 84.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-30",
        "name": "Tata Power - Choutuppal Toll Hub (Hyd-Vijayawada NH65)",
        "operator": "Tata Power",
        "lat": 17.245,
        "lng": 78.895,
        "address": "Hyderabad-Vijayawada Highway NH65, Choutuppal",
        "landmark": "Choutuppal Toll Rest Stop",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571551",
        "rating": 4.5,
        "reviewCount": 171,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:23:25.324671+00:00",
            "freshnessScore": 90.4,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rohan Batra",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-31",
        "name": "Zeon Charging - Zeon Fast Charger - Suryapet 7-Star Food Court (NH65)",
        "operator": "Zeon Charging",
        "lat": 17.145,
        "lng": 79.625,
        "address": "Hyderabad-Vijayawada Highway NH65, Suryapet",
        "landmark": "7-Star Highway Food Court",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571525",
        "rating": 4.6,
        "reviewCount": 80,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:17:25.324671+00:00",
            "freshnessScore": 85.6,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-32",
        "name": "Statiq - Kodad Highway Rest Stop (NH65)",
        "operator": "Statiq",
        "lat": 16.998,
        "lng": 79.965,
        "address": "Hyderabad-Vijayawada Highway NH65, Kodad",
        "landmark": "Kodad Oasis Plaza",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571571",
        "rating": 4.9,
        "reviewCount": 56,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:57:25.324671+00:00",
            "freshnessScore": 69.6,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Arjun Reddy",
            "reportedByBadge": "Highway Hero",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-33",
        "name": "ChargeZone - Igatpuri Waypoint (Samruddhi Mahamarg)",
        "operator": "ChargeZone",
        "lat": 19.695,
        "lng": 73.565,
        "address": "Samruddhi Mahamarg KM 45, Igatpuri Interchange",
        "landmark": "Igatpuri Expressway Gateway",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571567",
        "rating": 4.7,
        "reviewCount": 143,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "QUEUE",
            "queueCount": 1,
            "lastReportedAt": "2026-08-16T07:20:25.324671+00:00",
            "freshnessScore": 88.0,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-34",
        "name": "Tata Power - Sinnar Shirdi Interchange (Samruddhi)",
        "operator": "Tata Power",
        "lat": 19.845,
        "lng": 74.015,
        "address": "Samruddhi Mahamarg, Shirdi Waypoint Plaza",
        "landmark": "Shirdi Interchange Fast Hub",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571539",
        "rating": 4.6,
        "reviewCount": 210,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:24:25.324671+00:00",
            "freshnessScore": 91.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Priya Nair",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-35",
        "name": "Statiq - Aurangabad Shendra Hub (Samruddhi)",
        "operator": "Statiq",
        "lat": 19.885,
        "lng": 75.455,
        "address": "Samruddhi Mahamarg, Shendra Interchange",
        "landmark": "AURIC City Expressway Gate",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571536",
        "rating": 4.4,
        "reviewCount": 223,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:06:25.324671+00:00",
            "freshnessScore": 76.8,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "Kilowatt King",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-36",
        "name": "Zeon Charging - Zeon Ultra-Fast - Murthal Haveli (Delhi-Chd NH44)",
        "operator": "Zeon Charging",
        "lat": 29.025,
        "lng": 77.078,
        "address": "Delhi-Chandigarh Highway NH44, Murthal",
        "landmark": "Near Amrik Sukhdev & Haveli",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571517",
        "rating": 4.5,
        "reviewCount": 41,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 120.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "OCCUPIED",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:55:25.324671+00:00",
            "freshnessScore": 68.0,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Vikram Patel",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-37",
        "name": "Tata Power - Karnal Oasis Tourist Resort (NH44)",
        "operator": "Tata Power",
        "lat": 29.685,
        "lng": 76.985,
        "address": "Delhi-Chandigarh Highway NH44, Karnal",
        "landmark": "Karnal Oasis Food Plaza",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571555",
        "rating": 4.8,
        "reviewCount": 143,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "Bharat DC-001",
                "powerKw": 15.0,
                "totalCount": 1,
                "availableCount": 1,
                "pricePerKwh": 12.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 13.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T07:09:25.324671+00:00",
            "freshnessScore": 79.2,
            "freshnessLabel": "Fresh",
            "confidence": 0.95,
            "reportedBy": "Rahul Sharma",
            "reportedByBadge": "City Cruiser",
            "note": "Charging operational with solid power delivery."
        }
    },
    {
        "id": "st-hwy-38",
        "name": "Statiq - Panipat Toll Superhub (NH44)",
        "operator": "Statiq",
        "lat": 29.388,
        "lng": 76.965,
        "address": "Delhi-Chandigarh Highway NH44, Panipat Toll",
        "landmark": "Panipat Skyway Hub",
        "city": "Expressways",
        "state": "National Highways",
        "pincode": "571588",
        "rating": 4.6,
        "reviewCount": 235,
        "operatingHours": "24/7",
        "contactPhone": "+91 1800-209-8282",
        "amenities": [
            "24/7 Washroom",
            "EV Lounge",
            "Tyre Inflator",
            "Highway Dhaba",
            "Starbucks",
            "Cafe",
            "CCTV",
            "Security Guard"
        ],
        "connectors": [
            {
                "id": "c1",
                "type": "CCS2",
                "powerKw": 120.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 19.5,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c2",
                "type": "CCS2",
                "powerKw": 60.0,
                "totalCount": 2,
                "availableCount": 1,
                "pricePerKwh": 18.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            },
            {
                "id": "c3",
                "type": "Type2",
                "powerKw": 22.0,
                "totalCount": 2,
                "availableCount": 2,
                "pricePerKwh": 14.0,
                "pricePerMin": 0,
                "flatParkingFee": 0
            }
        ],
        "status": {
            "state": "FREE",
            "queueCount": 0,
            "lastReportedAt": "2026-08-16T06:53:25.324671+00:00",
            "freshnessScore": 66.4,
            "freshnessLabel": "Recent",
            "confidence": 0.95,
            "reportedBy": "Ananya Deshmukh",
            "reportedByBadge": "Charger Scout",
            "note": "Charging operational with solid power delivery."
        }
    }
]
    
    formatted_stations = []
    for raw in raw_stations:
        st_dict = {
            "id": raw["id"],
            "name": raw["name"],
            "operator": raw["operator"],
            "location": {
                "type": "Point",
                "coordinates": [raw["lng"], raw["lat"]]
            },
            "address": raw["address"],
            "landmark": raw.get("landmark"),
            "city": raw["city"],
            "state": raw["state"],
            "pincode": raw["pincode"],
            "connectors": raw["connectors"],
            "amenities": raw["amenities"],
            "rating": raw["rating"],
            "reviewCount": raw["reviewCount"],
            "status": {
                "state": raw["status"]["state"],
                "queueCount": raw["status"]["queueCount"],
                "lastReportedAt": raw["status"]["lastReportedAt"],
                "freshnessScore": raw["status"]["freshnessScore"],
                "freshnessLabel": raw["status"]["freshnessLabel"],
                "confidence": raw["status"]["confidence"],
                "reportedBy": raw["status"]["reportedBy"],
                "reportedByBadge": raw["status"]["reportedByBadge"],
                "note": raw["status"].get("note")
            },
            "isApproved": True,
            "photos": [
                "https://images.unsplash.com/photo-1593941707882-a5bba14938c7?auto=format&fit=crop&w=800&q=80",
                "https://images.unsplash.com/photo-1558441719-216972e2cf6a?auto=format&fit=crop&w=800&q=80"
            ],
            "operatingHours": raw.get("operatingHours", "24/7"),
            "contactPhone": raw.get("contactPhone", "+91 1800-209-8282"),
            "createdAt": now.isoformat()
        }
        formatted_stations.append(st_dict)
        
    return formatted_stations

def create_seed_users() -> List[Dict[str, Any]]:
    return [
        {
            "id": "usr-01",
            "phone": "9876543210",
            "name": "Rahul Sharma",
            "city": "Bengaluru",
            "evModel": "Tata Nexon EV Max",
            "evBatteryKwh": 40.5,
            "evClaimedRangeKm": 437,
            "evRealRangeKm": 285,
            "xp": 1450,
            "level": 5,
            "rankTitle": "Kilowatt King",
            "badges": [
                {"id": "b1", "name": "Charger Scout", "icon": "🧭", "description": "Reported 5+ live charger status updates"},
                {"id": "b2", "name": "Kilowatt King", "icon": "⚡", "description": "Completed 20+ verified charging check-ins"},
                {"id": "b3", "name": "Zero Emission Pioneer", "icon": "🌱", "description": "Prevented 1,500+ kg CO2 through EV journeys"}
            ],
            "checkinsCount": 38,
            "stationsAddedCount": 4,
            "reviewsCount": 19,
            "isVerifiedDriver": True,
            "isAdmin": True
        },
        {
            "id": "usr-02",
            "phone": "9123456789",
            "name": "Priya Nair",
            "city": "Bengaluru",
            "evModel": "Mahindra XUV400 EV",
            "evBatteryKwh": 39.4,
            "evClaimedRangeKm": 456,
            "evRealRangeKm": 290,
            "xp": 820,
            "level": 3,
            "rankTitle": "City Cruiser",
            "badges": [
                {"id": "b1", "name": "Charger Scout", "icon": "🧭", "description": "Reported 5+ live charger status updates"},
                {"id": "b4", "name": "Night Owl Charger", "icon": "🌙", "description": "Checked in at midnight off-peak hours"}
            ],
            "checkinsCount": 14,
            "stationsAddedCount": 1,
            "reviewsCount": 8,
            "isVerifiedDriver": True,
            "isAdmin": False
        },
        {
            "id": "usr-03",
            "phone": "9811223344",
            "name": "Rohan Batra",
            "city": "Delhi NCR",
            "evModel": "MG ZS EV",
            "evBatteryKwh": 50.3,
            "evClaimedRangeKm": 461,
            "evRealRangeKm": 330,
            "xp": 1280,
            "level": 4,
            "rankTitle": "Highway Hero",
            "badges": [
                {"id": "b1", "name": "Charger Scout", "icon": "🧭", "description": "Reported 5+ live charger status updates"},
                {"id": "b2", "name": "Highway Hero", "icon": "🛣️", "description": "Checked in at 3+ highway corridor chargers"}
            ],
            "checkinsCount": 22,
            "stationsAddedCount": 3,
            "reviewsCount": 12,
            "isVerifiedDriver": True,
            "isAdmin": False
        }
    ]

def create_seed_community_posts() -> List[Dict[str, Any]]:
    now = datetime.now(timezone.utc)
    return [
        {
            "id": "post-01",
            "userId": "usr-01",
            "userName": "Rahul Sharma",
            "userBadge": "Kilowatt King",
            "title": "Bangalore to Mysuru in Nexon EV Max with 28% to spare!",
            "content": "Cruised on the new expressway at 90 km/h with 22°C AC on throughout. Stopped at Zeon Ramanagara for just 15 mins to stretch and grabbed an espresso. Charged 14 kWh in 16 mins. Effortless drive!",
            "evModel": "Tata Nexon EV Max",
            "routeTaken": "Bangalore - Mysuru Expressway (145 km)",
            "stationTaggedId": "st-hwy-01",
            "stationTaggedName": "Zeon Fast Charger - Highway Grand Ramanagara",
            "efficiencyWhKm": 138.0,
            "photos": ["https://images.unsplash.com/photo-1563720223185-11003d516935?auto=format&fit=crop&w=800&q=80"],
            "tags": ["RoadTrip", "Expressway", "NexonEV", "ZeonFastCharge"],
            "likesCount": 34,
            "commentsCount": 5,
            "comments": [
                {"id": "c1", "userId": "usr-02", "userName": "Priya Nair", "userBadge": "City Cruiser", "text": "Awesome! How was the queue at Ramanagara?", "createdAt": (now - timedelta(hours=2)).isoformat()},
                {"id": "c2", "userId": "usr-01", "userName": "Rahul Sharma", "userBadge": "Kilowatt King", "text": "Zero queue! Both 120kW guns were open.", "createdAt": (now - timedelta(hours=1)).isoformat()}
            ],
            "createdAt": (now - timedelta(hours=5)).isoformat()
        },
        {
            "id": "post-02",
            "userId": "usr-03",
            "userName": "Rohan Batra",
            "userBadge": "Highway Hero",
            "title": "Delhi to Jaipur Road Trip Guide for EV Drivers",
            "content": "Did the 280km trip on NH48 in my MG ZS EV. Started with 95%, made a single 25-minute stop at the Highway Hub before Neemrana. Don't worry about range, there are CCS2 fast chargers every 35km now on this route.",
            "evModel": "MG ZS EV",
            "routeTaken": "Delhi - Gurgaon - Neemrana - Jaipur (280 km)",
            "stationTaggedId": "st-del-02",
            "stationTaggedName": "Statiq EV Superhub - Cyber City",
            "efficiencyWhKm": 146.0,
            "photos": ["https://images.unsplash.com/photo-1593941707882-a5bba14938c7?auto=format&fit=crop&w=800&q=80"],
            "tags": ["DelhiJaipur", "NH48", "MGZSEV", "EVHighway"],
            "likesCount": 49,
            "commentsCount": 8,
            "comments": [],
            "createdAt": (now - timedelta(days=1)).isoformat()
        }
    ]
