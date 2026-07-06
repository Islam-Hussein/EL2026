"""Write a Python program to get info about your location."""

import requests


def get_info_location():
    """Write your solution here. Don't forget to return the result at the end."""
    req= requests.get("https://ipinfo.io/json")
    data = req.json()
    location_info = {"ip": data["ip"], "city": data["city"],"region": data["region"],"country": data["country"],"loc": data["loc"],"org": data["org"]}
    return location_info

if __name__ == "__main__":
    location_info = get_info_location()
    assert "ip" in location_info, "Test case failed"
    assert "city" in location_info, "Test case failed"
    assert "region" in location_info, "Test case failed"
    assert "country" in location_info, "Test case failed"
    assert "loc" in location_info, "Test case failed"
    assert "org" in location_info, "Test case failed"
