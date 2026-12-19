# Connor M. McKay
# 12/6/26


print("Intersection Points File")

'''
CSES Problem Set:
Intersection Points
https://cses.fi/problemset/task/1740/



Given n horizontal and vertical line segments, your task is to calculate the number of their intersection points.
You can assume that no parallel line segments intersect, and no endpoint of a line segment is an intersection point.

Input:
The first line has an integer n: the number of line segments.
Then there are n lines describing the line segments. Each line has four integers: x_1, y_1, x_2 and y_2: a line segment begins at point (x_1,y_1) and ends at point (x_2,y_2).

Output:
Print the number of intersection points.

Constraints:
1 <= n <= 10^5
-10^6 <= x_1 <= x_2 <= 10^6
-10^6 <= y_1 <= y_2 <= 10^6
(x_1,y_1) != (x_2,y_2)

Example
Input:
3
2 3 7 3
3 1 3 5
6 2 6 6

Output:
2



'''

# take in random number 'n' of line segments

# random on whether horizontal or vertical
    # random boolean value (1/0, True/False): horizontal = 1 vertical = 0

# starts to create line segment, follows rules for creation
    # needs to have an x1/x2 match or y1/y2 match (not both, XOR)
    # EX: Start(-3,7) --> End(-10,7) [horizontal]
    #     Start(12, -5) --> End(12, 4) [vertical]

# takes 3 generated random numbers: 1 for the match and 2 for forming the distance betwwen endpoints

# repeads the loop 'n' number of times to construct the line segment field


import numpy as np
import matplotlib.pyplot as plt

# 1 <= n <= 10^5
# -10^6 <= x_1 <= x_2 <= 10^6   this means that -10^6 --> 10^6 is the range for the Start & End
# -10^6 <= y_1 <= y_2 <= 10^6


# [GENERATE_SEGMENTS]
def generate_segments():
    print("ENTERING: generate_segments")
    
    # n = # of line segments (user input)
    print("Enter the number of random line segments:" )
    n_display = n = int(input())
    print(f'{n} line segments have been created')

    # range of horizontal/vertical line's end points
    range_low = (-(10**6))
    range_high = (10**6)

    # master list of line segments
    line_segments = []
    
    # loop to add "lines" to np.array
    while n > 0:
        # generates a single random variable within bounds
        random_value_match = np.random.randint(low=range_low, high=range_high)
        random_value_1 = np.random.randint(low=range_low, high=range_high)
        random_value_2 = np.random.randint(low=range_low, high=range_high)
        
        #        (    x1,                 y1,                  x2,               y2     )
        # hor: [random_value(1), random_value(match), random_value(2), random_value(match)]
        # ver: [random_value(match), random_value(1), random_value(match), random_value(2)]
        
        # horizontal/vertical decider
        rng = np.random.default_rng()
        orientation_decider = rng.integers(0, 2, dtype=bool)  # true/false
        if orientation_decider == True:
            # make the horizontal line
            hor_line = [random_value_1, random_value_match, random_value_2, random_value_match]
            line_segments.append(hor_line)
            #print(f"{n}) Horizontal: {hor_line}")
        else:
            # make the horizontal line
            ver_line = [random_value_match, random_value_1, random_value_match, random_value_2]
            line_segments.append(ver_line)
            #print(f"{n}) Vertical: {ver_line}")
            
        n = n - 1

    #print(f"\n Last assigned random value? :  {random_value_match}")
    #print(f"Master list of line segments :  {line_segments}")
    
    line_segments = np.array(line_segments) # converting to np.array for easy analysis/manipulation
    
    return line_segments, n_display


# [IINTERSECTION_IDENTIFIER]
def intersection_identifier(test_list):
    print("ENTERING: intersection_identifier")
    
    horizontal_list = []
    vertical_list = []
    
    for segment in test_list:
        if segment[1] == segment[3]:  # horizontal (y1 == y2)
            horizontal_list.append(segment)
        else:                         # vertical (x1 == x2), but if y1 isn't the same as y2
            vertical_list.append(segment)  # then that means that x1 must be equal to x2 (no lines where neither are ==)
        
        
    #print(test_list)
    #print(f"hor_list {horizontal_list}")
    #print(f"ver_list {vertical_list}")
    
    intersection_count = 0  # numer of intersectoins 
    
    for horizontal_line in horizontal_list:
        for vertical_line in vertical_list:
            if min(horizontal_line[0], horizontal_line[2]) < vertical_line[0] < max(horizontal_line[0], horizontal_line[2]):
                if min(vertical_line[1], vertical_line[3]) < horizontal_line[1] < max(vertical_line[1], vertical_line[3]):
                    #print("Intersection Found!!!")
                    intersection_count += 1

    print(intersection_count)
    return intersection_count



# [GRAPH_SEGMENTTS]
def graph_segments(line_segments, n_display, intersection_count):
    print(f"\n ENTERING: line_segments")
    #print(line_segments)
    
    x1, y1, x2, y2 = np.array(line_segments).T
    
    plt.title(f'Number of line segments: {n_display}   Number of intersections: {intersection_count}')
    
    plt.axhline(0, color='red', linewidth=2, alpha=0.7, zorder=0)   
    plt.axvline(0, color='green', linewidth=2, alpha=0.7, zorder=0)

    plt.scatter(x1, y1, color='blue', label='Start (x1, y1)', zorder=2)
    plt.scatter(x2, y2, color='red', label='End (x2, y2)', zorder=2)

    plt.plot([x1, x2], [y1, y2], color='black', zorder=1)

    plt.legend()
    plt.grid(True)
    plt.show()







line_segments, n_display = generate_segments()
intersection_count = intersection_identifier(line_segments)
graph_segments(line_segments, n_display, intersection_count)













