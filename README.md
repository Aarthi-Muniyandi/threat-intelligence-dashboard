# Threat Intelligence Dashboard

A Python-based cybersecurity mini project that analyzes IP addresses using the AbuseIPDB API and classifies them as Safe, Suspicious, or Malicious.

## Features

- Reads multiple IP addresses from a file
- Queries AbuseIPDB API
- Retrieves Abuse Confidence Score
- Color-coded terminal output
- API keys stored securely using environment variables

## Technologies Used

- Python
- Requests
- Colorama
- Python-dotenv
- AbuseIPDB API

## Project Structure

```
threat-dashboard/
│
├── main.py
├── ips.txt
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

## Setup

Create a `.env` file:

```text
ABUSEIPDB_API_KEY=your_api_key_here
```

Add sample IPs to `ips.txt`:

```text
8.8.8.8
1.1.1.1
185.220.101.45
```

Run:

```bash
python main.py
```

## Sample Output

```text
THREAT INTELLIGENCE REPORT

8.8.8.8 | Score: 0 | SAFE
1.1.1.1 | Score: 0 | SAFE
185.220.101.45 | Score: 95 | MALICIOUS
```

## Future Improvements

- VirusTotal integration
- Shodan integration
- Threat scoring system
- CSV export
- Web dashboard
- Historical analysis

## Author

Aarthi M
Cybersecurity Learning Project
