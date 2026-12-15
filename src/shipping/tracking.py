def track_shipment(tracking_id):
    if not tracking_id:
        return "Invalid tracking ID"

    return "Shipment in transit"
