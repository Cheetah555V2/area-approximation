import math

def is_inside(position, radius = 1):
    return position[0]*position[0] + position[1]*position[1] <= radius # for circle

if __name__ == "__main__":
    x_max = 2
    x_min = -2

    y_max = 2
    y_min = -2

    eps = 0.00005

    n = 10

    prev_approx_area = None
    approx_area = None

    while prev_approx_area is None or abs(approx_area - prev_approx_area) > eps: # type: ignore
        
        prev_approx_area = approx_area

        height_x = (x_max - x_min)/n
        
        height_y = (y_max - y_min)/n

        x = []
        y = []

        for i in range(n+1):
            x.append(x_min + height_x * i)
            y.append(y_min + height_y * i)
        
        inside_box = 0
        edge_box = 0

        for i in range(n):
            for j in range(n):
                
                corner = ((x[i], y[j]), (x[i], y[j+1]), (x[i+1], y[j]), (x[i+1], y[j+1]))
                
                if is_inside(corner[0]) and is_inside(corner[1]) and is_inside(corner[2]) and is_inside(corner[3]):
                    inside_box += 1
                elif is_inside(corner[0]) or is_inside(corner[1]) or is_inside(corner[2]) or is_inside(corner[3]):
                    edge_box += 1
        
        approx_area = (inside_box * height_x * height_y) + (edge_box * height_x * height_y / 2) # over counting

        print(f"n = {n}; area = {approx_area}")
        n += 1