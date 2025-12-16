import requests
from bs4 import BeautifulSoup
def scrape_reddit_programming():
    url = "https://www.gooday.co.il/%D7%A0%D7%97%D7%99%D7%AA%D7%95%D7%AA-%D7%95%D7%94%D7%9E%D7%A8%D7%90%D7%95%D7%AA"
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3"}
   
    # Send an HTTP GET request to the URL with custom headers
    response = requests.get(url, headers=headers)
   
    # Check if the request was successful
    if response.status_code == 200:

        # Parse the HTML content using BeautifulSoup
        soup = BeautifulSoup(response.text, "html.parser")
       
        for div in soup.find_all("div"):
            city = div.find("span", class_="city")
            company = div.find("span", class_="company")
            flight = div.find("span", class_="flight")

            if city and company and flight:
                print({
                    "city": city.get_text(strip=True),
                    "company": company.get_text(strip=True),
                    "flight": flight.get_text(strip=True)
                })

if __name__ == "__main__":
    scrape_reddit_programming()
