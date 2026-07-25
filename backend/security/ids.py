from datetime import datetime, timedelta

# Store request information for each IP
request_tracker = {}

# Configuration
REQUEST_LIMIT = 10
TIME_WINDOW = timedelta(seconds=60)


def detect_intrusion(ip_address):

    current_time = datetime.now()

    # First request from this IP
    if ip_address not in request_tracker:

        request_tracker[ip_address] = {
            "count": 1,
            "start_time": current_time,
            "alert_sent": False
        }

        return False

    record = request_tracker[ip_address]

    # Reset if time window has expired
    if current_time - record["start_time"] > TIME_WINDOW:

        request_tracker[ip_address] = {
            "count": 1,
            "start_time": current_time,
            "alert_sent": False
        }

        return False

    # Count request
    record["count"] += 1

    # Send only one alert per time window
    if record["count"] > REQUEST_LIMIT and not record["alert_sent"]:

        record["alert_sent"] = True

        return True

    return False