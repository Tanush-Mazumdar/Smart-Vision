def estimate_distance(box_area):
    if box_area > 100000:
        return "Very Close"
    elif box_area > 30000:
        return "Close"
    else: 
        return "Far"