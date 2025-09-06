# NETWORK-TRAFFIC-ANALYZER
# Network Traffic Analyzer - Advanced Version

## Overview

This project is an advanced network traffic analyzer with a real-time web dashboard. It allows monitoring of network traffic, protocol distribution, and top IPs on your local network. It supports:

- Real-time network traffic visualization
- Multi-threaded packet capture
- Bandwidth per IP & bytes/sec analysis
- Suspicious traffic detection / alerts
- SNMP integration for device monitoring
- GeoIP mapping for IP locations
- Web-based admin interface for browsing past reports
- Dockerized deployment for easy setup

---

## Installation

1. Clone the repository:

git clone <NETWORK-TRAFFIC-ANALYZER>
cd network-traffic-analyzer

2. Install required Python packages:

pip install -r requirements.txt


3. Run the application:

python app.py

4. Open your browser at:

http://127.0.0.1:8050

---

## Usage

- The dashboard updates in real time with captured network traffic.
- Protocol distribution is displayed as a bar chart.
- Top talking IP addresses are displayed as a pie chart.
- Dashboard refreshes every second by default.

---

## Docker Deployment

To run using Docker:

1. Build the Docker image:

docker build -t network-analyzer .

2. Run the container:

docker run -p 8050:8050 network-analyzer

markdown
Copy code

3. Access the dashboard in your browser at:

http://127.0.0.1:8050
---

## Notes

- Make sure to run the script with **administrator/root privileges** if required for capturing packets.  
- Works best on Windows, Linux, or macOS with Python 3.10+ and Dash 3.x.  
- For advanced monitoring, consider integrating with SNMP-enabled devices and GeoIP databases.  

---

## Future Improvements

- Add historical data storage with CSV or database
- Alerts for suspicious traffic patterns
- Customizable dashboard widgets
- Support for multiple network interfaces
- PDF report generation for captured traffic
