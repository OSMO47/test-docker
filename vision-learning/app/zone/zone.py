ZONE = {
    "x1": 200,
    "y1": 100,
    "x2": 500,
    "y2": 400
}

def inside_zone(cx, cy):

    return (
        ZONE["x1"] < cx < ZONE["x2"]
        and
        ZONE["y1"] < cy < ZONE["y2"]
    )