def quadrants(x,y):
    if x>0 and y>0:
        return "Quadrant I"
    elif x<0 and y>0:
        return "Quadrant II"
    elif x<0 and y<0:
        return "Quadrant III"
    elif x>0 and y<0:
        return "Quadrant IV"
    elif x==0 and y==0:
        return "Origin"
    elif x==0:
        return "Lies on y axis"
    else:
        return "Lies on x axis"
    
x=float(input("Enter a x-coordinate:"))
y=float(input("Enter a y-coordinate:"))
result=quadrants(x,y)
print(f"The point ({x},{y}) lies in: {result}")
