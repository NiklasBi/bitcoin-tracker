import requests
from datetime import datetime

# Bitcoin Preis abrufen
url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=eur"
response = requests.get(url)
data = response.json()

preis = data["bitcoin"]["eur"]
zeitpunkt = datetime.now().strftime("%d.%m.%Y %H:%M")

print(f"Bitcoin Preis am {zeitpunkt}: {preis:,.2f} €")
