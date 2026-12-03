def greet(name):
    return f"Hello, {name}!"
message=greet("Rama")
print(message)


def add(a,b):
    return a+b
print(add(3,5))

def min_max(numbers):
    return min(numbers), max(numbers)
low, high=min_max([10,4,25,8])
print(low, high)

def summarize(*scores,**meta):
    avg=sum(scores)/len(scores)
    return{"average":avg, "details":meta}
print(summarize(80,90,100, subject="math", term=1))

def area_perimeter_of_circle(radius):
    area=3.14*radius*radius
    perimeter=2*3.14*radius
    return area, perimeter
print(area_perimeter_of_circle(10))

    

    