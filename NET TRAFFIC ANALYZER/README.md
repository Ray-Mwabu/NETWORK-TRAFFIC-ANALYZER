# Network Traffic Analyzer - Advanced Version

Features:
- Real-time web dashboard with Dash/Plotly
- Multi-threaded packet capture
- Bandwidth per IP & bytes/sec analysis
- Suspicious traffic detection / alerts
- SNMP integration for device monitoring
- GeoIP mapping for IP locations
- Web-based admin interface for browsing past reports
- Dockerized deployment

## Installation
1. Clone the repo
2. Install dependencies:
   pip install -r requirements.txt
3. Run the app:
   python app.py
4. Access dashboard: http://127.0.0.1:8050

## Docker
Build and run:
   docker build -t network-analyzer .
   docker run -p 8050:8050 network-analyzer
