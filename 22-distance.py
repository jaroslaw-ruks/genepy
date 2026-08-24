def dist(points):
    point_min=points[0]
    point_max=points[0]
    for point in points:
        if point_min > point:
            point_min = point
        if point_max < point:
            point_max = point
    return(point_max-point_min)