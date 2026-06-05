def get_direction(center_x, frame_width):
    if center_x < frame_width / 3:
        return "Left"
    elif center_x > (frame_width * 2 / 3):
        return "Right"
    else:
        return "front of you"