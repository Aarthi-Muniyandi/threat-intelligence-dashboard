import requests
from colorama import Fore, init
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("ABUSEIPDB_API_KEY")

headers = {
    "Key": API_KEY,
    "Accept": "application/json"
}

init(autoreset=True)

with open("ips.txt", "r") as file:
    ips = [line.strip() for line in file]

print("\nTHREAT INTELLIGENCE REPORT\n")

for ip in ips:

    url = "https://api.abuseipdb.com/api/v2/check"

    params = {
        "ipAddress": ip,
        "maxAgeInDays": 90
    }

    response = requests.get(
        url,
        headers=headers,
        params=params
    )

    data = response.json()

    score = data["data"]["abuseConfidenceScore"]

    if score >= 50:
        color = Fore.RED
        status = "MALICIOUS"

    elif score >= 20:
        color = Fore.YELLOW
        status = "SUSPICIOUS"

    else:
        color = Fore.GREEN
        status = "SAFE"

    print(
        color +
        f"{ip} | Score: {score} | {status}"
    )