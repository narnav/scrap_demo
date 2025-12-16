from bs4 import BeautifulSoup
import requests

url = "https://www.gooday.co.il/נחיתות-והמראות"
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3"}
   
    # Send an HTTP GET request to the URL with custom headers
response = requests.get(url, headers=headers)
# response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")
# data = requests.get("https://example.com/api/flights?type=landing").json()

# Replace the selector below with the actual flight container selector
flight_containers = soup.find_all("div", class_="flight-row")
print(flight_containers)
for flight in flight_containers:
    city      = flight.find("span", class_="city")
    company   = flight.find("span", class_="company")
    number    = flight.find("span", class_="flight")
    eta       = flight.find("span", class_="eta")         # Estimated Time
    status    = flight.find("span", class_="status")      # optional

    print({
        "city":     city.get_text(strip=True) if city else None,
        "company":  company.get_text(strip=True) if company else None,
        "flight":   number.get_text(strip=True) if number else None,
        "ETA":      eta.get_text(strip=True) if eta else None,
        "status":   status.get_text(strip=True) if status else None
    })
