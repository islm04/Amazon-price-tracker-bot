from bs4 import BeautifulSoup
import requests
from dotenv import load_dotenv
import smtplib
import os
load_dotenv()

wanted_price = int(os.getenv("MY_PRICE"))
my_email = os.getenv("MY_EMAIL")
my_password = os.getenv("PASSWORD")

response = requests.get(url=os.getenv("SITE_URL"))
soup = BeautifulSoup(response.text, "html.parser")

# Scraping the price
price_whole = soup.find(name="span", class_="a-price-whole")
price_whole = int(price_whole.getText()[0:-1])
price_fraction = soup.find(name="span", class_="a-price-fraction")
price_fraction = int(price_fraction.getText()) / 100
total_price = price_whole + price_fraction

if total_price <= wanted_price:
    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(user=my_email, password=my_password)
        connection.sendmail(
            from_addr=my_email,
            to_addrs=my_email,
            msg=f"The product that you wanted to buy is now available ${total_price}",
        )