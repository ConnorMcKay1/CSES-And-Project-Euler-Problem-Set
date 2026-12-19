print("Calculation Temporary File")

# ## 5 segments, 1 intersection:
# 5) Horizontal: [994403, -62550, -98724, -62550]
# 4) Vertical: [-648337, 783087, -648337, -612584]
# 3) Horizontal: [-828896, -632469, -540574, -632469]
# 2) Horizontal: [-994898, -40098, 194422, -40098]
# 1) Vertical: [165261, 291323, 165261, 708439]

# ## 5 segments, 3 intersections:
# 5) Horizontal: [576876, 686689, -844047, 686689]
# 4) Vertical: [175404, -561150, 175404, 833148]
# 3) Horizontal: [-154810, 211681, 369583, 211681]
# 2) Vertical: [-303519, -666251, -303519, -504544]
# 1) Horizontal: [-230078, -353150, 680778, -353150]


### scaled down version:

# ## 5 segments, 1 intersection:
# 5) Vertical: [93, 34, 93, 89]
# 4) Vertical: [-59, 96, -59, 44]   int01
# 3) Horizontal: [-75, 58, -56, 58] int01
# 2) Vertical: [35, -54, 35, 23]
# 1) Vertical: [65, 4, 65, -44]

# ## 5 segments, 2 intersections:
# 5) Horizontal: [-54, 45, -68, 45]
# 4) Horizontal: [98, 1, 33, 1]   int02
# 3) Vertical: [83, 72, 83, -85]  int01, int02
# 2) Horizontal: [27, 8, 97, 8]   int01
# 1) Vertical: [79, 51, 79, 37]

import numpy as np
import matplotlib.pyplot as plt

# 5) Vertical: [93, 34, 93, 89]
# 4) Vertical: [-59, 96, -59, 44]   int01
# 3) Horizontal: [-75, 58, -56, 58] int01
# 2) Vertical: [35, -54, 35, 23]
# 1) Vertical: [65, 4, 65, -44]

test_list = []

test_list.append([93, 34, 93, 89])
test_list.append([-59, 96, -59, 44]) #int01
test_list.append([-75, 58, -56, 58]) #int01
test_list.append([35, -54, 35, 23])
test_list.append([65, 4, 65, -44])

def intersection_identifier(test_list):
    print("ENTERING: intersection_identifier")
    
    hor_list = []
    ver_list = []
    
    for segment in test_list:
        if segment[1] == segment[3]:  # horizontal (y1 == y2)
            hor_list.append(segment)
        else:                         # vertical (x1 == x2), but if y1 isn't the same as y2
            ver_list.append(segment)  # then that means that x1 must be equal to x2 (no lines where neither are ==)
        
        
    print(test_list)
    print(f"hor_list {hor_list}")
    print(f"ver_list {ver_list}")
    
    #print(test_list)
    
    
intersection_identifier(test_list)
    
    












