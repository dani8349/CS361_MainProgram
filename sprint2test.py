import requests
import json

# Base URLs (Update these with the actual host/port where your services are running)
BASE_URLS = {
    "unit_converter": "http://localhost:5001/convert",
    "anomaly_detector": "http://localhost:5002/detect",
    "location_resolver": "http://localhost:5003/location/resolve",
    "statistical_analysis": "http://localhost:5004/analyze"
}

def test_microservices():
    print("--- Starting Microservice Integration Test ---\n")

    # 1. Test Unit Converter
    unit_request = {"value": 10, "from": "km", "to": "mi"}
    print(f"[1/4] Testing Unit Converter: Converting {unit_request['value']} {unit_request['from']} to {unit_request['to']}...")
    try:
        res = requests.post(BASE_URLS["unit_converter"], json=unit_request)
        print(f"Response: {res.json()}\n")
    except Exception as e:
        print(f"Error connecting to Unit Converter: {e}\n")

    # 2. Test Anomaly Detector
    anomaly_request = {
        "data": [5.0, 5.2, 5.1, 5.0, 12.8],
        "method": "zscore",
        "threshold": 2.0
    }
    print(f"[2/4] Testing Anomaly Detector: Analyzing {anomaly_request['data']}...")
    try:
        res = requests.post(BASE_URLS["anomaly_detector"], json=anomaly_request)
        print(f"Response: {res.json()}\n")
    except Exception as e:
        print(f"Error connecting to Anomaly Detector: {e}\n")

    # 3. Test Location Resolver
    location_request = {
        "Request_id": "test-123",
        "Service": "location-resolver",
        "Payload": {
            "Query": "Monterey Bay",
            "Search_radius_km": 50,
            "Max_stations": 3
        }
    }
    print(f"[3/4] Testing Location Resolver: Resolving '{location_request['Payload']['Query']}'...")
    try:
        res = requests.post(BASE_URLS["location_resolver"], json=location_request)
        print(f"Response: {res.json()}\n")
    except Exception as e:
        print(f"Error connecting to Location Resolver: {e}\n")

    # 4. Test Statistical Analysis
    stats_request = {
        "data": [1.2, 2.3, 1.1, 4.5],
        "ops": ["mean", "trend"]
    }
    print(f"[4/4] Testing Statistical Analysis: Calculating {stats_request['ops']} for {stats_request['data']}...")
    try:
        res = requests.post(BASE_URLS["statistical_analysis"], json=stats_request)
        print(f"Response: {res.json()}\n")
    except Exception as e:
        print(f"Error connecting to Statistical Analysis: {e}\n")

    print("--- Integration Test Complete ---")

if __name__ == "__main__":
    test_microservices()